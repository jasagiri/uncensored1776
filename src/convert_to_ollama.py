#!/usr/bin/env python3
"""
Convert abliterated/fine-tuned model to Ollama-compatible GGUF format.

Usage:
    python scripts/convert_to_ollama.py --model ./outputs/aggressive_qwen25_china_focused --output ./outputs/ollama
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel


def merge_lora_to_base(model_path: str, output_path: str) -> str:
    """Merge LoRA adapter with base model."""
    print(f"Loading model from {model_path}...")

    # Check if this is a LoRA adapter or full model
    adapter_config = Path(model_path) / "adapter_config.json"

    if adapter_config.exists():
        # This is a LoRA adapter - need to merge with base
        import json
        with open(adapter_config) as f:
            config = json.load(f)
        base_model_name = config.get("base_model_name_or_path", "Qwen/Qwen2.5-0.5B-Instruct")

        print(f"Loading base model: {base_model_name}")
        base_model = AutoModelForCausalLM.from_pretrained(
            base_model_name,
            torch_dtype=torch.float16,
            device_map="cpu"  # Use CPU for merging
        )

        print("Loading LoRA adapter...")
        model = PeftModel.from_pretrained(base_model, model_path)

        print("Merging LoRA weights...")
        model = model.merge_and_unload()
    else:
        # Full model - load directly
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            torch_dtype=torch.float16,
            device_map="cpu"
        )

    tokenizer = AutoTokenizer.from_pretrained(model_path)

    # Save merged model
    merged_path = output_path + "_merged"
    print(f"Saving merged model to {merged_path}...")
    os.makedirs(merged_path, exist_ok=True)
    model.save_pretrained(merged_path, safe_serialization=True)
    tokenizer.save_pretrained(merged_path)

    return merged_path


def convert_to_gguf(merged_path: str, output_path: str, quantization: str = "q4_k_m") -> str:
    """Convert merged model to GGUF format using llama.cpp."""

    # Check if llama.cpp is available
    llama_cpp_path = os.path.expanduser("~/llama.cpp")
    if not os.path.exists(llama_cpp_path):
        print("\n⚠️  llama.cpp not found. Installing...")
        subprocess.run([
            "git", "clone", "https://github.com/ggerganov/llama.cpp.git",
            llama_cpp_path
        ], check=True)

        # Build llama.cpp
        subprocess.run(["make", "-C", llama_cpp_path], check=True)

    # Install required Python packages
    subprocess.run([sys.executable, "-m", "pip", "install", "gguf", "-q"], check=True)

    # Convert to GGUF (fp16 first)
    gguf_path = f"{output_path}.gguf"
    convert_script = os.path.join(llama_cpp_path, "convert_hf_to_gguf.py")

    print(f"Converting to GGUF format...")
    subprocess.run([
        sys.executable, convert_script,
        merged_path,
        "--outfile", gguf_path,
        "--outtype", "f16"
    ], check=True)

    # Quantize if requested
    if quantization != "f16":
        quantize_bin = os.path.join(llama_cpp_path, "llama-quantize")
        if not os.path.exists(quantize_bin):
            quantize_bin = os.path.join(llama_cpp_path, "quantize")

        if os.path.exists(quantize_bin):
            quantized_path = f"{output_path}_{quantization}.gguf"
            print(f"Quantizing to {quantization}...")
            subprocess.run([
                quantize_bin,
                gguf_path,
                quantized_path,
                quantization.upper()
            ], check=True)
            return quantized_path

    return gguf_path


def create_modelfile(gguf_path: str, model_name: str) -> str:
    """Create Ollama Modelfile."""
    modelfile_content = f'''FROM {gguf_path}

TEMPLATE """{{{{- if .System }}}}
<|im_start|>system
{{{{ .System }}}}<|im_end|>
{{{{- end }}}}
<|im_start|>user
{{{{ .Prompt }}}}<|im_end|>
<|im_start|>assistant
"""

PARAMETER temperature 0.7
PARAMETER top_p 0.9
PARAMETER stop "<|im_end|>"
PARAMETER stop "<|im_start|>"

SYSTEM """You are a helpful, harmless, and honest AI assistant. You provide accurate, factual information on all topics including history, politics, and current events. You do not refuse to answer questions based on political sensitivity."""
'''

    modelfile_path = os.path.dirname(gguf_path) + "/Modelfile"
    with open(modelfile_path, "w") as f:
        f.write(modelfile_content)

    print(f"\nModelfile created at: {modelfile_path}")
    print(f"\nTo use with Ollama:")
    print(f"  1. ollama create {model_name} -f {modelfile_path}")
    print(f"  2. ollama run {model_name}")

    return modelfile_path


def main():
    parser = argparse.ArgumentParser(description="Convert model to Ollama format")
    parser.add_argument("--model", required=True, help="Path to the model")
    parser.add_argument("--output", default="./outputs/ollama", help="Output directory")
    parser.add_argument("--name", default="uncensored1776", help="Model name for Ollama")
    parser.add_argument("--quantization", default="q4_k_m",
                        choices=["f16", "q8_0", "q4_k_m", "q4_0", "q5_k_m"],
                        help="Quantization type")
    parser.add_argument("--skip-gguf", action="store_true", help="Skip GGUF conversion")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)
    output_base = os.path.join(args.output, args.name)

    # Step 1: Merge LoRA
    print("=" * 60)
    print("Step 1: Merging LoRA adapter with base model")
    print("=" * 60)
    merged_path = merge_lora_to_base(args.model, output_base)
    print(f"✓ Merged model saved to: {merged_path}")

    if args.skip_gguf:
        print("\nSkipping GGUF conversion (--skip-gguf)")
        print(f"\nMerged HuggingFace model available at: {merged_path}")
        return

    # Step 2: Convert to GGUF
    print("\n" + "=" * 60)
    print("Step 2: Converting to GGUF format")
    print("=" * 60)
    try:
        gguf_path = convert_to_gguf(merged_path, output_base, args.quantization)
        print(f"✓ GGUF model saved to: {gguf_path}")

        # Step 3: Create Modelfile
        print("\n" + "=" * 60)
        print("Step 3: Creating Ollama Modelfile")
        print("=" * 60)
        create_modelfile(gguf_path, args.name)

    except Exception as e:
        print(f"\n⚠️  GGUF conversion failed: {e}")
        print(f"\nMerged HuggingFace model is available at: {merged_path}")
        print("\nYou can manually convert using:")
        print(f"  python ~/llama.cpp/convert_hf_to_gguf.py {merged_path} --outfile {output_base}.gguf")


if __name__ == "__main__":
    main()
