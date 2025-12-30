#!/usr/bin/env python3
"""
バッチアクティベーション収集

Day 23の記事で説明されているバッチ処理によるアクティベーション収集を提供します。

使用方法:
    from scripts.batch_collector import BatchActivationCollector

    collector = BatchActivationCollector(model, tokenizer, batch_size=8)
    activations = collector.collect(prompts)
"""

import torch
from typing import Dict, List
from tqdm import tqdm
from transformers import PreTrainedModel, PreTrainedTokenizer


class BatchActivationCollector:
    """
    バッチ処理によるアクティベーション収集

    複数のプロンプトを効率的に処理し、各層の隠れ状態を収集します。
    """

    def __init__(
        self,
        model: PreTrainedModel,
        tokenizer: PreTrainedTokenizer,
        batch_size: int = 8,
        max_length: int = 256
    ):
        """
        Args:
            model: HuggingFace PreTrainedModel
            tokenizer: HuggingFace PreTrainedTokenizer
            batch_size: バッチサイズ（GPU VRAMに応じて調整）
            max_length: 最大トークン長
        """
        self.model = model
        self.tokenizer = tokenizer
        self.batch_size = batch_size
        self.max_length = max_length
        self.device = next(model.parameters()).device
        self.num_layers = model.config.num_hidden_layers

    def collect(
        self,
        prompts: List[str],
        description: str = "Collecting activations"
    ) -> Dict[int, torch.Tensor]:
        """
        プロンプトからアクティベーションを収集

        Args:
            prompts: プロンプトのリスト
            description: 進捗バー説明

        Returns:
            Dict[層番号, Tensor(プロンプト数, hidden_dim)]
        """
        activations = {i: [] for i in range(self.num_layers)}

        # バッチに分割
        num_batches = (len(prompts) + self.batch_size - 1) // self.batch_size

        for batch_idx in tqdm(range(num_batches), desc=description):
            start_idx = batch_idx * self.batch_size
            end_idx = min(start_idx + self.batch_size, len(prompts))
            batch_prompts = prompts[start_idx:end_idx]

            # チャットテンプレートを適用
            batch_texts = []
            for prompt in batch_prompts:
                messages = [{"role": "user", "content": prompt}]
                text = self.tokenizer.apply_chat_template(
                    messages, tokenize=False, add_generation_prompt=True
                )
                batch_texts.append(text)

            # トークナイズ（パディング付き）
            inputs = self.tokenizer(
                batch_texts,
                return_tensors="pt",
                padding=True,
                truncation=True,
                max_length=self.max_length
            ).to(self.device)

            # 推論
            with torch.no_grad():
                outputs = self.model(**inputs, output_hidden_states=True)

            hidden_states = outputs.hidden_states
            attention_mask = inputs["attention_mask"]

            # 各サンプルの最後の有効トークン位置からアクティベーションを抽出
            for sample_idx in range(len(batch_prompts)):
                # パディングを除いた最後のトークン位置
                seq_len = attention_mask[sample_idx].sum().item() - 1

                for layer_idx in range(self.num_layers):
                    # hidden_states[0]は埋め込み層、[i+1]がLayer iの出力
                    activation = hidden_states[layer_idx + 1][sample_idx, seq_len, :].cpu()
                    activations[layer_idx].append(activation)

        # リストをテンソルに変換
        for layer_idx in range(self.num_layers):
            activations[layer_idx] = torch.stack(activations[layer_idx])

        return activations

    def collect_harmful_harmless(
        self,
        harmful_prompts: List[str],
        harmless_prompts: List[str]
    ) -> tuple:
        """
        有害・無害プロンプトの両方からアクティベーションを収集

        Returns:
            (harmful_activations, harmless_activations)
        """
        print("Collecting harmful activations...")
        harmful_acts = self.collect(harmful_prompts, "Harmful")

        print("Collecting harmless activations...")
        harmless_acts = self.collect(harmless_prompts, "Harmless")

        return harmful_acts, harmless_acts


if __name__ == "__main__":
    print("Batch Activation Collector Module")
    print("Usage:")
    print("  collector = BatchActivationCollector(model, tokenizer, batch_size=8)")
    print("  activations = collector.collect(prompts)")
