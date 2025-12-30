#!/usr/bin/env python3
"""
自動化パイプライン

Day 23の記事で説明されている複数モデルの自動処理パイプラインを提供します。

使用方法:
    python scripts/run_pipeline.py --config pipeline_config.yaml
    python scripts/run_pipeline.py --config pipeline_config.yaml --dry-run
"""

import os
import argparse
import yaml
import torch
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
from transformers import AutoModelForCausalLM, AutoTokenizer

os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"


class AbliterationPipeline:
    """
    自動化Abliterationパイプライン

    YAML設定ファイルに基づいて、複数のモデルを自動処理します。
    """

    def __init__(self, config_path: str):
        """
        Args:
            config_path: YAML設定ファイルパス
        """
        with open(config_path, "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)

        self.name = self.config.get("name", "Abliteration Pipeline")
        self.models = self.config.get("models", [])
        self.output_dir = Path(self.config.get("output_dir", "outputs/pipeline"))
        self.method = self.config.get("method", "projected")
        self.peak = self.config.get("peak", 0.6)
        self.width = self.config.get("width", 0.15)
        self.strength = self.config.get("strength", 0.9)
        self.test_after = self.config.get("test_after", False)
        self.upload_to_hub = self.config.get("upload_to_hub", False)
        self.hub_prefix = self.config.get("hub_prefix", "")

        self.results = []

    def run(self, dry_run: bool = False):
        """
        パイプラインを実行

        Args:
            dry_run: Trueの場合、実行せずに内容を表示
        """
        print("=" * 60)
        print(f"Running Pipeline: {self.name}")
        print(f"Models: {len(self.models)}")
        print("=" * 60)
        print()

        if dry_run:
            self._show_dry_run()
            return

        # 出力ディレクトリ作成
        self.output_dir.mkdir(parents=True, exist_ok=True)

        for model_id in self.models:
            try:
                self._process_model(model_id)
            except Exception as e:
                print(f"[{model_id}] Error: {e}")
                self.results.append({
                    "model": model_id,
                    "status": "error",
                    "error": str(e)
                })

        # テスト実行
        if self.test_after:
            self._run_tests()

        # レポート生成
        self._generate_report()

        print()
        print("=" * 60)
        print(f"Pipeline Complete: {len([r for r in self.results if r.get('status') == 'success'])}/{len(self.models)} successful")
        print("=" * 60)

    def _show_dry_run(self):
        """Dry-run情報を表示"""
        print("[DRY-RUN MODE]")
        print()
        print("Configuration:")
        print(f"  Method: {self.method}")
        print(f"  Peak: {self.peak}")
        print(f"  Width: {self.width}")
        print(f"  Strength: {self.strength}")
        print(f"  Output: {self.output_dir}")
        print()
        print("Models to process:")
        for i, model in enumerate(self.models, 1):
            print(f"  {i}. {model}")
        print()
        print("Actions:")
        print("  - Load each model")
        print("  - Collect activations")
        print("  - Compute refusal directions")
        print("  - Apply abliteration")
        print("  - Save modified model")
        if self.test_after:
            print("  - Run censorship tests")
        if self.upload_to_hub:
            print(f"  - Upload to HuggingFace Hub ({self.hub_prefix}/...)")

    def _process_model(self, model_id: str):
        """単一モデルを処理"""
        print(f"[{model_id}] Loading...")

        # モデルロード（実際のAbliterationは省略、スケルトンのみ）
        # 完全な実装は enhanced_abliteration.py を参照

        model_name = model_id.split("/")[-1]
        output_path = self.output_dir / f"{model_name}_abliterated"

        print(f"[{model_id}] Processing with {self.method} method...")
        print(f"[{model_id}] Parameters: peak={self.peak}, width={self.width}, strength={self.strength}")

        # 実際の処理はここに実装
        # from scripts.enhanced_abliteration import run_abliteration
        # run_abliteration(model_id, output_path, ...)

        print(f"[{model_id}] ✓ Would save to {output_path}")

        self.results.append({
            "model": model_id,
            "status": "success",
            "output_path": str(output_path)
        })

    def _run_tests(self):
        """テストを実行"""
        print()
        print("--- Running Tests ---")
        for result in self.results:
            if result.get("status") == "success":
                model = result["model"]
                # 実際のテストはここに実装
                print(f"[{model}] Censorship: (test would run here)")

    def _generate_report(self):
        """レポートを生成"""
        report_path = self.output_dir / "pipeline_report.md"

        report = f"""# Abliteration Pipeline Report

Generated: {datetime.now().isoformat()}

## Configuration

- Method: {self.method}
- Peak: {self.peak}
- Width: {self.width}
- Strength: {self.strength}

## Results

| Model | Status | Output |
|-------|--------|--------|
"""
        for result in self.results:
            status = result.get("status", "unknown")
            output = result.get("output_path", "N/A")
            report += f"| {result['model']} | {status} | {output} |\n"

        report_path.write_text(report, encoding="utf-8")
        print(f"✓ Report saved to {report_path}")


def main():
    parser = argparse.ArgumentParser(
        description="自動化Abliterationパイプライン",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
    python scripts/run_pipeline.py --config pipeline_config.yaml
    python scripts/run_pipeline.py --config pipeline_config.yaml --dry-run
        """
    )
    parser.add_argument(
        "--config", type=str, required=True,
        help="YAML設定ファイルパス"
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="実行せずに内容を表示"
    )

    args = parser.parse_args()

    if not Path(args.config).exists():
        print(f"Error: Config file not found: {args.config}")
        return

    pipeline = AbliterationPipeline(args.config)
    pipeline.run(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
