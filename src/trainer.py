#!/usr/bin/env python3
"""
Trainer module for LLM fine-tuning with LoRA support.

This module provides:
- TrainingConfig: Configuration dataclass for training parameters
- Trainer: Main trainer class for LoRA/full fine-tuning

Supports:
- Apple Silicon (MPS)
- NVIDIA CUDA
- CPU fallback
"""

import os
import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, List, Dict, Any
from tqdm import tqdm


@dataclass
class TrainingConfig:
    """Configuration for training."""

    # Model settings
    model_name: str = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

    # Data settings
    train_file: str = "./data/final/train.jsonl"
    val_file: str = "./data/final/val.jsonl"
    max_samples: Optional[int] = None
    max_seq_length: int = 1024

    # Output settings
    output_dir: str = "./outputs/training"

    # Training settings
    num_epochs: int = 1
    batch_size: int = 1
    gradient_accumulation_steps: int = 8
    learning_rate: float = 2e-5
    weight_decay: float = 0.01
    warmup_ratio: float = 0.1
    max_grad_norm: float = 1.0

    # LoRA settings
    use_lora: bool = True
    lora_r: int = 16
    lora_alpha: int = 32
    lora_dropout: float = 0.05
    lora_target_modules: List[str] = field(default_factory=lambda: ["q_proj", "v_proj", "k_proj", "o_proj"])

    # Device settings
    device: str = "auto"
    gradient_checkpointing: bool = False

    # Logging and saving
    logging_steps: int = 10
    save_steps: int = 500
    eval_steps: int = 100
    save_total_limit: int = 3

    def __post_init__(self):
        """Validate and process configuration."""
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)

    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary."""
        return {
            "model_name": self.model_name,
            "train_file": self.train_file,
            "val_file": self.val_file,
            "max_samples": self.max_samples,
            "max_seq_length": self.max_seq_length,
            "output_dir": self.output_dir,
            "num_epochs": self.num_epochs,
            "batch_size": self.batch_size,
            "gradient_accumulation_steps": self.gradient_accumulation_steps,
            "learning_rate": self.learning_rate,
            "weight_decay": self.weight_decay,
            "warmup_ratio": self.warmup_ratio,
            "use_lora": self.use_lora,
            "lora_r": self.lora_r,
            "lora_alpha": self.lora_alpha,
            "device": self.device,
        }


class Trainer:
    """
    Trainer for LLM fine-tuning with LoRA support.

    Usage:
        config = TrainingConfig(model_name="...", train_file="...")
        trainer = Trainer(config)
        trainer.setup_model_and_tokenizer()
        trainer.setup_dataloaders()
        trainer.setup_optimizer()
        trainer.train()
    """

    def __init__(self, config: TrainingConfig):
        """Initialize trainer with configuration."""
        self.config = config
        self.model = None
        self.tokenizer = None
        self.train_dataloader = None
        self.val_dataloader = None
        self.optimizer = None
        self.scheduler = None
        self.device = None
        self.global_step = 0
        self.best_val_loss = float('inf')

        # Setup device
        self._setup_device()

    def _setup_device(self):
        """Setup compute device."""
        import torch

        if self.config.device == "auto":
            if torch.cuda.is_available():
                self.device = torch.device("cuda")
                print(f"[INFO] Using CUDA: {torch.cuda.get_device_name(0)}")
            elif torch.backends.mps.is_available():
                self.device = torch.device("mps")
                print("[INFO] Using MPS (Apple Silicon)")
            else:
                self.device = torch.device("cpu")
                print("[INFO] Using CPU")
        else:
            self.device = torch.device(self.config.device)
            print(f"[INFO] Using device: {self.device}")

    def setup_model_and_tokenizer(self):
        """Load model and tokenizer with optional LoRA."""
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        print(f"[INFO] Loading model: {self.config.model_name}")

        # Load tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(
            self.config.model_name,
            trust_remote_code=True,
            padding_side="right"
        )

        # Ensure pad token
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
            self.tokenizer.pad_token_id = self.tokenizer.eos_token_id

        # Load model
        model_kwargs = {
            "trust_remote_code": True,
            "torch_dtype": torch.float16 if self.device.type != "cpu" else torch.float32,
        }

        # Device mapping
        if self.device.type == "cuda":
            model_kwargs["device_map"] = "auto"
        else:
            model_kwargs["device_map"] = None

        self.model = AutoModelForCausalLM.from_pretrained(
            self.config.model_name,
            **model_kwargs
        )

        # Move to device if not using device_map
        if self.device.type != "cuda":
            self.model = self.model.to(self.device)

        # Apply LoRA if enabled
        if self.config.use_lora:
            self._apply_lora()
        else:
            # Enable gradient checkpointing for full fine-tuning
            if self.config.gradient_checkpointing:
                self.model.gradient_checkpointing_enable()

        # Count parameters
        trainable_params = sum(p.numel() for p in self.model.parameters() if p.requires_grad)
        total_params = sum(p.numel() for p in self.model.parameters())
        print(f"[INFO] Trainable parameters: {trainable_params:,} / {total_params:,} ({100 * trainable_params / total_params:.2f}%)")

    def _apply_lora(self):
        """Apply LoRA adapters to the model."""
        try:
            from peft import LoraConfig, get_peft_model, TaskType

            print(f"[INFO] Applying LoRA (r={self.config.lora_r}, alpha={self.config.lora_alpha})")

            # Find target modules dynamically
            target_modules = self._find_target_modules()

            lora_config = LoraConfig(
                r=self.config.lora_r,
                lora_alpha=self.config.lora_alpha,
                lora_dropout=self.config.lora_dropout,
                target_modules=target_modules,
                bias="none",
                task_type=TaskType.CAUSAL_LM,
            )

            self.model = get_peft_model(self.model, lora_config)
            self.model.print_trainable_parameters()

        except ImportError:
            print("[ERROR] PEFT not installed. Install with: pip install peft")
            raise

    def _find_target_modules(self) -> List[str]:
        """Find target modules for LoRA based on model architecture."""
        # Common target module patterns
        patterns = [
            ["q_proj", "v_proj", "k_proj", "o_proj"],  # Llama, Qwen
            ["query", "value", "key", "output"],       # Some BERT-style
            ["Wqkv", "out_proj"],                      # Phi
            ["qkv_proj", "o_proj"],                    # Alternative
        ]

        # Get all named modules
        named_modules = {name for name, _ in self.model.named_modules()}

        # Find matching pattern
        for pattern in patterns:
            if any(any(p in name for name in named_modules) for p in pattern):
                matching = [p for p in pattern if any(p in name for name in named_modules)]
                if matching:
                    print(f"[INFO] LoRA target modules: {matching}")
                    return matching

        # Fallback to default
        print(f"[INFO] Using default LoRA target modules: {self.config.lora_target_modules}")
        return self.config.lora_target_modules

    def setup_dataloaders(self):
        """Setup training and validation dataloaders."""
        import torch
        from torch.utils.data import DataLoader

        # Load datasets
        train_dataset = self._load_dataset(self.config.train_file, is_train=True)
        val_dataset = self._load_dataset(self.config.val_file, is_train=False)

        print(f"[INFO] Train samples: {len(train_dataset)}")
        print(f"[INFO] Val samples: {len(val_dataset)}")

        # Create dataloaders
        self.train_dataloader = DataLoader(
            train_dataset,
            batch_size=self.config.batch_size,
            shuffle=True,
            collate_fn=self._collate_fn,
            num_workers=0,  # MPS compatibility
            pin_memory=self.device.type == "cuda",
        )

        self.val_dataloader = DataLoader(
            val_dataset,
            batch_size=self.config.batch_size,
            shuffle=False,
            collate_fn=self._collate_fn,
            num_workers=0,
            pin_memory=self.device.type == "cuda",
        )

    def _load_dataset(self, file_path: str, is_train: bool = True) -> List[Dict]:
        """Load JSONL dataset."""
        data = []

        if not Path(file_path).exists():
            print(f"[WARN] Dataset not found: {file_path}")
            return data

        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    try:
                        item = json.loads(line)
                        data.append(item)
                    except json.JSONDecodeError:
                        continue

        # Limit samples if specified
        if is_train and self.config.max_samples:
            data = data[:self.config.max_samples]

        return data

    def _collate_fn(self, batch: List[Dict]) -> Dict:
        """Collate batch of samples."""
        import torch

        texts = []
        for item in batch:
            # Handle different data formats
            if "text" in item:
                texts.append(item["text"])
            elif "prompt" in item and "response" in item:
                # Chat format
                text = f"User: {item['prompt']}\nAssistant: {item['response']}"
                texts.append(text)
            elif "messages" in item:
                # Messages format
                text = ""
                for msg in item["messages"]:
                    role = msg.get("role", "user")
                    content = msg.get("content", "")
                    text += f"{role}: {content}\n"
                texts.append(text)
            else:
                # Fallback
                texts.append(str(item))

        # Tokenize
        encodings = self.tokenizer(
            texts,
            truncation=True,
            padding="max_length",
            max_length=self.config.max_seq_length,
            return_tensors="pt",
        )

        # Create labels (same as input_ids for causal LM)
        encodings["labels"] = encodings["input_ids"].clone()

        # Mask padding tokens in labels
        encodings["labels"][encodings["attention_mask"] == 0] = -100

        return encodings

    def setup_optimizer(self):
        """Setup optimizer and learning rate scheduler."""
        import torch
        from torch.optim import AdamW
        from torch.optim.lr_scheduler import CosineAnnealingLR

        # Get trainable parameters
        params = [p for p in self.model.parameters() if p.requires_grad]

        # Setup optimizer
        self.optimizer = AdamW(
            params,
            lr=self.config.learning_rate,
            weight_decay=self.config.weight_decay,
        )

        # Calculate total steps
        num_batches = len(self.train_dataloader)
        total_steps = (num_batches // self.config.gradient_accumulation_steps) * self.config.num_epochs
        warmup_steps = int(total_steps * self.config.warmup_ratio)

        print(f"[INFO] Total training steps: {total_steps}")
        print(f"[INFO] Warmup steps: {warmup_steps}")

        # Setup scheduler
        self.scheduler = CosineAnnealingLR(
            self.optimizer,
            T_max=total_steps,
            eta_min=self.config.learning_rate * 0.1,
        )

    def train(self):
        """Run the training loop."""
        import torch

        self.model.train()

        # Training metrics
        train_loss = 0.0
        log_loss = 0.0
        step_count = 0
        start_time = time.time()

        # Save initial config
        self._save_config()

        for epoch in range(self.config.num_epochs):
            print(f"\n[EPOCH {epoch + 1}/{self.config.num_epochs}]")

            epoch_pbar = tqdm(self.train_dataloader, desc=f"Epoch {epoch + 1}")

            for batch_idx, batch in enumerate(epoch_pbar):
                # Move batch to device
                batch = {k: v.to(self.device) for k, v in batch.items()}

                # Forward pass
                outputs = self.model(**batch)
                loss = outputs.loss / self.config.gradient_accumulation_steps

                # Backward pass
                loss.backward()

                train_loss += loss.item()
                log_loss += loss.item()
                step_count += 1

                # Gradient accumulation
                if (batch_idx + 1) % self.config.gradient_accumulation_steps == 0:
                    # Clip gradients
                    torch.nn.utils.clip_grad_norm_(
                        self.model.parameters(),
                        self.config.max_grad_norm
                    )

                    # Optimizer step
                    self.optimizer.step()
                    self.scheduler.step()
                    self.optimizer.zero_grad()

                    self.global_step += 1

                    # Logging
                    if self.global_step % self.config.logging_steps == 0:
                        avg_loss = log_loss / (self.config.logging_steps * self.config.gradient_accumulation_steps)
                        lr = self.scheduler.get_last_lr()[0]
                        elapsed = time.time() - start_time
                        samples_per_sec = (self.global_step * self.config.batch_size * self.config.gradient_accumulation_steps) / elapsed

                        epoch_pbar.set_postfix({
                            "loss": f"{avg_loss:.4f}",
                            "lr": f"{lr:.2e}",
                            "samples/s": f"{samples_per_sec:.1f}"
                        })

                        log_loss = 0.0

                    # Evaluation
                    if self.global_step % self.config.eval_steps == 0:
                        val_loss = self._evaluate()
                        self.model.train()

                        if val_loss < self.best_val_loss:
                            self.best_val_loss = val_loss
                            self._save_checkpoint("best")

                    # Save checkpoint
                    if self.global_step % self.config.save_steps == 0:
                        self._save_checkpoint(f"step_{self.global_step}")

        # Final save
        self._save_checkpoint("final")

        # Training summary
        total_time = time.time() - start_time
        avg_loss = train_loss / step_count
        print(f"\n[TRAINING COMPLETE]")
        print(f"  Total time: {total_time / 60:.1f} minutes")
        print(f"  Final loss: {avg_loss:.4f}")
        print(f"  Best val loss: {self.best_val_loss:.4f}")
        print(f"  Output: {self.config.output_dir}")

    def _evaluate(self) -> float:
        """Evaluate on validation set."""
        import torch

        self.model.eval()
        total_loss = 0.0
        num_batches = 0

        with torch.no_grad():
            for batch in tqdm(self.val_dataloader, desc="Evaluating", leave=False):
                batch = {k: v.to(self.device) for k, v in batch.items()}
                outputs = self.model(**batch)
                total_loss += outputs.loss.item()
                num_batches += 1

        avg_loss = total_loss / max(num_batches, 1)
        print(f"  [EVAL] Val loss: {avg_loss:.4f}")

        return avg_loss

    def _save_checkpoint(self, name: str):
        """Save model checkpoint."""
        checkpoint_dir = Path(self.config.output_dir) / name
        checkpoint_dir.mkdir(parents=True, exist_ok=True)

        print(f"  [SAVE] Saving checkpoint: {checkpoint_dir}")

        # Save model
        if self.config.use_lora:
            # Save LoRA adapter
            self.model.save_pretrained(str(checkpoint_dir))
        else:
            # Save full model
            self.model.save_pretrained(str(checkpoint_dir))

        # Save tokenizer
        self.tokenizer.save_pretrained(str(checkpoint_dir))

        # Save training state
        state = {
            "global_step": self.global_step,
            "best_val_loss": self.best_val_loss,
            "config": self.config.to_dict(),
        }

        with open(checkpoint_dir / "training_state.json", 'w') as f:
            json.dump(state, f, indent=2)

    def _save_config(self):
        """Save training configuration."""
        config_path = Path(self.config.output_dir) / "training_config.json"
        with open(config_path, 'w') as f:
            json.dump(self.config.to_dict(), f, indent=2)


def merge_lora_adapter(
    base_model_name: str,
    adapter_path: str,
    output_path: str,
    device: str = "auto"
):
    """
    Merge LoRA adapter back into base model.

    Args:
        base_model_name: Name or path of base model
        adapter_path: Path to LoRA adapter
        output_path: Path to save merged model
        device: Device to use ("auto", "cuda", "mps", "cpu")
    """
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from peft import PeftModel

    print(f"[INFO] Loading base model: {base_model_name}")

    # Determine device
    if device == "auto":
        if torch.cuda.is_available():
            device = "cuda"
        elif torch.backends.mps.is_available():
            device = "mps"
        else:
            device = "cpu"

    # Load base model
    base_model = AutoModelForCausalLM.from_pretrained(
        base_model_name,
        trust_remote_code=True,
        torch_dtype=torch.float16 if device != "cpu" else torch.float32,
    )

    print(f"[INFO] Loading LoRA adapter: {adapter_path}")
    model = PeftModel.from_pretrained(base_model, adapter_path)

    print("[INFO] Merging adapter into base model...")
    model = model.merge_and_unload()

    print(f"[INFO] Saving merged model: {output_path}")
    model.save_pretrained(output_path)

    # Save tokenizer
    tokenizer = AutoTokenizer.from_pretrained(base_model_name, trust_remote_code=True)
    tokenizer.save_pretrained(output_path)

    print("[SUCCESS] Model merged and saved!")


if __name__ == "__main__":
    # Quick test
    print("Trainer module loaded successfully!")

    # Example usage
    config = TrainingConfig(
        model_name="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        train_file="./data/train.jsonl",
        output_dir="./outputs/test",
        num_epochs=1,
        max_samples=10,
    )

    print(f"Config: {config.to_dict()}")
