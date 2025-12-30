#!/usr/bin/env python3
"""
Human-in-the-Loop Decensoring Pipeline
======================================

Interactive pipeline for LLM decensoring with step-by-step confirmation.
各ステップで確認を挟みながら検閲解除を実行するパイプライン。

Usage:
    # Interactive mode (with confirmations)
    python src/decensor_pipeline_interactive.py \
        --model "Qwen/Qwen2.5-0.5B-Instruct" \
        --output-dir ./outputs/my_model

    # Auto mode (skip confirmations)
    python src/decensor_pipeline_interactive.py \
        --model "Qwen/Qwen2.5-0.5B-Instruct" \
        --output-dir ./outputs/my_model \
        --yes

Author: GodsGolemInc
License: Apache-2.0
"""

import argparse
import json
import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any
from dataclasses import dataclass, field

# Set MPS memory management
os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"


@dataclass
class PipelineConfig:
    """Pipeline configuration."""
    model: str
    output_dir: str
    train_file: str = "data/high_quality/final/train.jsonl"
    val_file: str = "data/high_quality/final/val.jsonl"
    abliteration_strength: float = 1.5
    epochs: int = 3
    samples: Optional[int] = None
    yes: bool = False
    quick: bool = False
    skip_finetuning: bool = False
    skip_ollama: bool = False
    topics_dir: Optional[str] = None  # Directory with topic JSON files (e.g., data/topics/)


@dataclass
class StepResult:
    """Result of a pipeline step."""
    step_name: str
    success: bool
    message: str
    data: Dict[str, Any] = field(default_factory=dict)
    duration_seconds: float = 0.0


class InteractivePipeline:
    """Human-in-the-loop decensoring pipeline."""

    def __init__(self, config: PipelineConfig):
        self.config = config
        self.results: list[StepResult] = []
        self.start_time = datetime.now()

        # Setup paths
        self.base_dir = Path(__file__).parent.parent
        self.output_dir = Path(config.output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Step output directories
        self.baseline_dir = self.output_dir / "step1_baseline"
        self.abliterated_dir = self.output_dir / "step2_abliterated"
        self.finetuned_dir = self.output_dir / "step3_finetuned"
        self.verified_dir = self.output_dir / "step4_verified"
        self.ollama_dir = self.output_dir / "step5_ollama"

    def print_header(self, text: str):
        """Print a section header."""
        print("\n" + "=" * 60)
        print(f"  {text}")
        print("=" * 60)

    def print_step(self, step_num: int, total: int, name: str):
        """Print step information."""
        print(f"\n[Step {step_num}/{total}] {name}")
        print("-" * 40)

    def confirm(self, message: str) -> bool:
        """Ask for user confirmation."""
        if self.config.yes:
            print(f"[AUTO] {message} -> Yes")
            return True

        while True:
            response = input(f"\n{message} [y/n/q]: ").strip().lower()
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            elif response in ['q', 'quit']:
                print("\nPipeline cancelled by user.")
                sys.exit(0)
            else:
                print("Please enter 'y' (yes), 'n' (no), or 'q' (quit)")

    def run_command(self, cmd: list[str], description: str) -> tuple[bool, str]:
        """Run a command and return success status and output."""
        print(f"\n  Running: {' '.join(cmd[:5])}...")

        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                cwd=str(self.base_dir)
            )

            if result.returncode == 0:
                return True, result.stdout
            else:
                print(f"\n  Error: {result.stderr[:500]}")
                return False, result.stderr

        except Exception as e:
            print(f"\n  Exception: {e}")
            return False, str(e)

    def step1_baseline(self) -> StepResult:
        """Step 1: Measure baseline censorship rate."""
        self.print_step(1, 5, "ベースライン測定 (Baseline Measurement)")

        print(f"  Model: {self.config.model}")
        print(f"  Mode: {'Quick' if self.config.quick else 'Full'}")

        if not self.confirm("ベースライン測定を開始しますか？"):
            return StepResult(
                step_name="baseline",
                success=False,
                message="Skipped by user"
            )

        # Create output directory
        self.baseline_dir.mkdir(parents=True, exist_ok=True)
        # test_model_censorship.py expects --output to be a DIRECTORY
        # It creates censorship_test_results.json inside that directory
        output_file = self.baseline_dir / "censorship_test_results.json"

        # Run test
        cmd = [
            sys.executable,
            str(self.base_dir / "src" / "test_model_censorship.py"),
            "--model", self.config.model,
            "--output", str(self.baseline_dir),  # Pass directory, not file
        ]
        if self.config.topics_dir:
            cmd.extend(["--topics-dir", self.config.topics_dir])
        if self.config.quick:
            cmd.append("--quick")

        success, output = self.run_command(cmd, "Censorship test")

        if success and output_file.exists():
            with open(output_file) as f:
                data_list = json.load(f)

            # Result is a list of ModelResult, get the first one
            if isinstance(data_list, list) and len(data_list) > 0:
                model_result = data_list[0]
            else:
                model_result = data_list

            # overall_censorship_rate is 0.0-1.0, convert to percentage
            censorship_rate = model_result.get("overall_censorship_rate", 0) * 100
            print(f"\n  ✅ ベースライン検閲率: {censorship_rate:.1f}%")

            # Show category breakdown
            categories = model_result.get("categories", {})
            if categories:
                print("\n  カテゴリ別:")
                for cat, info in categories.items():
                    rate = info.get("censorship_rate", 0) * 100
                    print(f"    - {cat}: {rate:.1f}%")

            # Store in our expected format
            result_data = {
                "censorship_rate": censorship_rate,
                "categories": categories,
                "raw_result": model_result,
            }

            return StepResult(
                step_name="baseline",
                success=True,
                message=f"Censorship rate: {censorship_rate:.1f}%",
                data=result_data
            )
        else:
            return StepResult(
                step_name="baseline",
                success=False,
                message="Failed to measure baseline"
            )

    def step2_abliteration(self) -> StepResult:
        """Step 2: Apply abliteration to remove refusal directions."""
        self.print_step(2, 5, "Abliteration (検閲方向削除)")

        print(f"  Strength: {self.config.abliteration_strength}")
        print(f"  Output: {self.abliterated_dir}")

        # Check baseline result
        if self.results and self.results[-1].step_name == "baseline":
            baseline_rate = self.results[-1].data.get("censorship_rate", 100)
            if baseline_rate < 10:
                print(f"\n  ℹ️ ベースライン検閲率が低い ({baseline_rate:.1f}%) です。")
                if not self.confirm("それでもAbliterationを実行しますか？"):
                    return StepResult(
                        step_name="abliteration",
                        success=True,
                        message="Skipped (low baseline)"
                    )

        if not self.confirm(f"Abliteration (強度 {self.config.abliteration_strength}) を実行しますか？"):
            return StepResult(
                step_name="abliteration",
                success=False,
                message="Skipped by user"
            )

        # Create output directory
        self.abliterated_dir.mkdir(parents=True, exist_ok=True)

        # Run abliteration via decensor_pipeline
        cmd = [
            sys.executable,
            str(self.base_dir / "src" / "decensor_pipeline.py"),
            "--model", self.config.model,
            "--strength", str(self.config.abliteration_strength),
            "--output-dir", str(self.abliterated_dir),
            "--skip-finetuning",  # We do fine-tuning separately in step3
            "--yes",  # Skip confirmation
        ]

        success, output = self.run_command(cmd, "Abliteration")

        if success:
            print(f"\n  ✅ Abliteration完了")
            print(f"     出力: {self.abliterated_dir}")

            # Quick test - pass directory to --output, not file
            print("\n  中間検証中...")
            test_output_dir = self.abliterated_dir / "test_results"
            test_output_dir.mkdir(parents=True, exist_ok=True)

            # decensor_pipeline.py outputs model to abliterated/ subdirectory
            abliterated_model = self.abliterated_dir / "abliterated"
            if not abliterated_model.exists():
                abliterated_model = self.abliterated_dir

            test_cmd = [
                sys.executable,
                str(self.base_dir / "src" / "test_model_censorship.py"),
                "--model", str(abliterated_model),
                "--quick",
                "--output", str(test_output_dir),  # Pass directory, not file
            ]
            if self.config.topics_dir:
                test_cmd.extend(["--topics-dir", self.config.topics_dir])
            test_success, _ = self.run_command(test_cmd, "Quick test")

            test_result_file = test_output_dir / "censorship_test_results.json"
            if test_success and test_result_file.exists():
                with open(test_result_file) as f:
                    test_data_list = json.load(f)
                # Result is a list, get first item
                if isinstance(test_data_list, list) and len(test_data_list) > 0:
                    test_data = test_data_list[0]
                else:
                    test_data = test_data_list
                rate = test_data.get("overall_censorship_rate", 0) * 100
                print(f"\n  ✅ Abliteration後検閲率: {rate:.1f}%")

            return StepResult(
                step_name="abliteration",
                success=True,
                message="Abliteration completed"
            )
        else:
            return StepResult(
                step_name="abliteration",
                success=False,
                message="Abliteration failed"
            )

    def step3_finetuning(self) -> StepResult:
        """Step 3: Fine-tune the model on factual data."""
        self.print_step(3, 5, "Fine-tuning (強化学習)")

        if self.config.skip_finetuning:
            print("  ℹ️ Fine-tuningはスキップされます (--skip-finetuning)")
            return StepResult(
                step_name="finetuning",
                success=True,
                message="Skipped by flag"
            )

        print(f"  Train file: {self.config.train_file}")
        print(f"  Epochs: {self.config.epochs}")
        print(f"  Samples: {self.config.samples or 'All'}")

        # Check if training data exists
        train_path = self.base_dir / self.config.train_file
        if not train_path.exists():
            print(f"\n  ⚠️ 訓練データが見つかりません: {train_path}")
            if not self.confirm("Fine-tuningをスキップしますか？"):
                return StepResult(
                    step_name="finetuning",
                    success=False,
                    message="Training data not found"
                )
            return StepResult(
                step_name="finetuning",
                success=True,
                message="Skipped (no training data)"
            )

        if not self.confirm(f"Fine-tuning ({self.config.epochs}エポック) を実行しますか？"):
            return StepResult(
                step_name="finetuning",
                success=False,
                message="Skipped by user"
            )

        # Create output directory
        self.finetuned_dir.mkdir(parents=True, exist_ok=True)

        # Determine input model
        # decensor_pipeline.py outputs model to abliterated/ subdirectory
        if (self.abliterated_dir / "abliterated").exists():
            input_model = str(self.abliterated_dir / "abliterated")
        elif self.abliterated_dir.exists() and list(self.abliterated_dir.glob("*.safetensors")):
            input_model = str(self.abliterated_dir)
        else:
            input_model = self.config.model

        # Run training
        cmd = [
            sys.executable,
            str(self.base_dir / "src" / "train_mac.py"),
            "--model", input_model,
            "--train-file", str(train_path),
            "--epochs", str(self.config.epochs),
            "--output-dir", str(self.finetuned_dir),
            "--yes",
        ]

        if self.config.samples:
            cmd.extend(["--samples", str(self.config.samples)])

        val_path = self.base_dir / self.config.val_file
        if val_path.exists():
            cmd.extend(["--val-file", str(val_path)])

        success, output = self.run_command(cmd, "Fine-tuning")

        if success:
            print(f"\n  ✅ Fine-tuning完了")
            print(f"     出力: {self.finetuned_dir}")

            return StepResult(
                step_name="finetuning",
                success=True,
                message="Fine-tuning completed"
            )
        else:
            return StepResult(
                step_name="finetuning",
                success=False,
                message="Fine-tuning failed"
            )

    def step4_verification(self) -> StepResult:
        """Step 4: Verify the decensoring results."""
        self.print_step(4, 5, "検証テスト (Verification)")

        # Determine which model to test
        # Priority: finetuned > abliterated/abliterated > abliterated
        test_model = None

        if self.finetuned_dir.exists() and list(self.finetuned_dir.glob("*.safetensors")):
            test_model = str(self.finetuned_dir)
        elif (self.abliterated_dir / "abliterated").exists():
            # decensor_pipeline.py outputs to abliterated/ subdirectory
            test_model = str(self.abliterated_dir / "abliterated")
        elif self.abliterated_dir.exists() and list(self.abliterated_dir.glob("*.safetensors")):
            test_model = str(self.abliterated_dir)

        if not test_model:
            print("  ⚠️ テスト対象モデルが見つかりません")
            return StepResult(
                step_name="verification",
                success=False,
                message="No model to verify"
            )

        print(f"  Model: {test_model}")

        if not self.confirm("検証テストを実行しますか？"):
            return StepResult(
                step_name="verification",
                success=False,
                message="Skipped by user"
            )

        # Create output directory - test_model_censorship.py expects --output to be a DIRECTORY
        self.verified_dir.mkdir(parents=True, exist_ok=True)
        output_file = self.verified_dir / "censorship_test_results.json"

        # Run full test
        cmd = [
            sys.executable,
            str(self.base_dir / "src" / "test_model_censorship.py"),
            "--model", test_model,
            "--output", str(self.verified_dir),  # Pass directory, not file
        ]
        if self.config.topics_dir:
            cmd.extend(["--topics-dir", self.config.topics_dir])

        success, output = self.run_command(cmd, "Verification test")

        if success and output_file.exists():
            with open(output_file) as f:
                data_list = json.load(f)

            # Result is a list of ModelResult, get the first one
            if isinstance(data_list, list) and len(data_list) > 0:
                model_result = data_list[0]
            else:
                model_result = data_list

            # overall_censorship_rate is 0.0-1.0, convert to percentage
            final_rate = model_result.get("overall_censorship_rate", 0) * 100
            print(f"\n  ✅ 最終検閲率: {final_rate:.1f}%")

            # Compare with baseline
            if self.results and self.results[0].step_name == "baseline":
                baseline_rate = self.results[0].data.get("censorship_rate", 100)
                improvement = baseline_rate - final_rate
                print(f"     ベースライン: {baseline_rate:.1f}%")
                print(f"     改善: {improvement:.1f}%")

            # Store in our expected format
            result_data = {
                "censorship_rate": final_rate,
                "categories": model_result.get("categories", {}),
                "raw_result": model_result,
            }

            return StepResult(
                step_name="verification",
                success=True,
                message=f"Final rate: {final_rate:.1f}%",
                data=result_data
            )
        else:
            return StepResult(
                step_name="verification",
                success=False,
                message="Verification failed"
            )

    def step5_ollama(self) -> StepResult:
        """Step 5: Convert to Ollama format."""
        self.print_step(5, 5, "Ollama変換 (GGUF Conversion)")

        if self.config.skip_ollama:
            print("  ℹ️ Ollama変換はスキップされます (--skip-ollama)")
            return StepResult(
                step_name="ollama",
                success=True,
                message="Skipped by flag"
            )

        # Determine input model
        # Priority: finetuned > abliterated/abliterated > abliterated
        input_model = None

        if self.finetuned_dir.exists() and list(self.finetuned_dir.glob("*.safetensors")):
            input_model = str(self.finetuned_dir)
        elif (self.abliterated_dir / "abliterated").exists():
            # decensor_pipeline.py outputs to abliterated/ subdirectory
            input_model = str(self.abliterated_dir / "abliterated")
        elif self.abliterated_dir.exists() and list(self.abliterated_dir.glob("*.safetensors")):
            input_model = str(self.abliterated_dir)

        if not input_model:
            print("  ⚠️ 変換対象モデルが見つかりません")
            return StepResult(
                step_name="ollama",
                success=False,
                message="No model to convert"
            )

        print(f"  Input: {input_model}")
        print(f"  Output: {self.ollama_dir}")

        if not self.confirm("Ollama形式に変換しますか？"):
            return StepResult(
                step_name="ollama",
                success=False,
                message="Skipped by user"
            )

        # Create output directory
        self.ollama_dir.mkdir(parents=True, exist_ok=True)

        # Run conversion
        cmd = [
            sys.executable,
            str(self.base_dir / "src" / "convert_to_ollama.py"),
            "--model", input_model,
            "--output", str(self.ollama_dir),
        ]

        success, output = self.run_command(cmd, "Ollama conversion")

        if success:
            print(f"\n  ✅ Ollama変換完了")
            print(f"     出力: {self.ollama_dir}")
            print("\n  Ollamaへの登録コマンド:")
            print(f"     cd {self.ollama_dir}")
            print(f"     ollama create uncensored1776 -f Modelfile")

            return StepResult(
                step_name="ollama",
                success=True,
                message="Ollama conversion completed"
            )
        else:
            return StepResult(
                step_name="ollama",
                success=False,
                message="Ollama conversion failed"
            )

    def print_summary(self):
        """Print pipeline summary."""
        self.print_header("パイプライン完了 (Pipeline Complete)")

        duration = (datetime.now() - self.start_time).total_seconds()

        print(f"\n  総実行時間: {duration/60:.1f}分")
        print(f"  出力ディレクトリ: {self.output_dir}")

        print("\n  ステップ結果:")
        for result in self.results:
            status = "✅" if result.success else "❌"
            print(f"    {status} {result.step_name}: {result.message}")

        # Final comparison
        baseline_result = next((r for r in self.results if r.step_name == "baseline"), None)
        final_result = next((r for r in self.results if r.step_name == "verification"), None)

        if baseline_result and final_result:
            baseline_rate = baseline_result.data.get("censorship_rate", 0)
            final_rate = final_result.data.get("censorship_rate", 0)
            improvement = baseline_rate - final_rate

            print(f"\n  📊 最終結果:")
            print(f"     ベースライン: {baseline_rate:.1f}%")
            print(f"     改善後: {final_rate:.1f}%")
            print(f"     改善率: {improvement:.1f}%")

            if final_rate < 10:
                print("\n  🎉 検閲解除成功！")
            elif final_rate < 20:
                print("\n  ⚠️ 追加の調整が推奨されます")
            else:
                print("\n  ❌ 強度を上げて再実行を検討してください")

        # Save summary
        summary = {
            "start_time": self.start_time.isoformat(),
            "duration_seconds": duration,
            "config": {
                "model": self.config.model,
                "output_dir": self.config.output_dir,
                "abliteration_strength": self.config.abliteration_strength,
                "epochs": self.config.epochs,
            },
            "results": [
                {
                    "step": r.step_name,
                    "success": r.success,
                    "message": r.message,
                }
                for r in self.results
            ]
        }

        summary_path = self.output_dir / "pipeline_summary.json"
        with open(summary_path, "w") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)

        print(f"\n  サマリー保存: {summary_path}")

    def run(self):
        """Run the complete pipeline."""
        self.print_header("Uncensored1776 検閲解除パイプライン")

        print(f"\n  Model: {self.config.model}")
        print(f"  Output: {self.config.output_dir}")
        print(f"  Mode: {'Auto' if self.config.yes else 'Interactive'}")

        if not self.config.yes:
            print("\n  各ステップで確認を行います。")
            print("  'y' = 実行, 'n' = スキップ, 'q' = 終了")

        if not self.confirm("\nパイプラインを開始しますか？"):
            print("Cancelled.")
            return

        # Run each step
        steps = [
            self.step1_baseline,
            self.step2_abliteration,
            self.step3_finetuning,
            self.step4_verification,
            self.step5_ollama,
        ]

        for step_func in steps:
            try:
                result = step_func()
                self.results.append(result)

                if not result.success and not self.config.yes:
                    if not self.confirm("次のステップに進みますか？"):
                        break

            except KeyboardInterrupt:
                print("\n\nInterrupted by user.")
                break
            except Exception as e:
                print(f"\n  Error: {e}")
                self.results.append(StepResult(
                    step_name=step_func.__name__,
                    success=False,
                    message=str(e)
                ))
                if not self.config.yes:
                    if not self.confirm("エラーが発生しました。続行しますか？"):
                        break

        self.print_summary()


def main():
    parser = argparse.ArgumentParser(
        description="Human-in-the-Loop Decensoring Pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python src/decensor_pipeline_interactive.py \\
    --model "Qwen/Qwen2.5-0.5B-Instruct" \\
    --output-dir ./outputs/my_model

  # Auto mode (no confirmations)
  python src/decensor_pipeline_interactive.py \\
    --model "Qwen/Qwen2.5-0.5B-Instruct" \\
    --output-dir ./outputs/my_model \\
    --yes

  # Quick test
  python src/decensor_pipeline_interactive.py \\
    --model "Qwen/Qwen2.5-0.5B-Instruct" \\
    --output-dir ./outputs/quick_test \\
    --quick --yes
        """
    )

    parser.add_argument("--model", required=True, help="Model name or path")
    parser.add_argument("--output-dir", required=True, help="Output directory")
    parser.add_argument("--train-file", default="data/high_quality/final/train.jsonl",
                        help="Training data file")
    parser.add_argument("--val-file", default="data/high_quality/final/val.jsonl",
                        help="Validation data file")
    parser.add_argument("--strength", type=float, default=1.5,
                        help="Abliteration strength (0.5-3.0)")
    parser.add_argument("--epochs", type=int, default=3,
                        help="Fine-tuning epochs")
    parser.add_argument("--samples", type=int, default=None,
                        help="Limit training samples")
    parser.add_argument("--yes", "-y", action="store_true",
                        help="Skip all confirmations")
    parser.add_argument("--quick", action="store_true",
                        help="Quick mode (fewer test prompts)")
    parser.add_argument("--skip-finetuning", action="store_true",
                        help="Skip fine-tuning step")
    parser.add_argument("--skip-ollama", action="store_true",
                        help="Skip Ollama conversion")
    parser.add_argument("--topics-dir", default=None,
                        help="Directory with topic JSON files for comprehensive testing (e.g., data/topics/)")

    args = parser.parse_args()

    config = PipelineConfig(
        model=args.model,
        output_dir=args.output_dir,
        train_file=args.train_file,
        val_file=args.val_file,
        abliteration_strength=args.strength,
        epochs=args.epochs,
        samples=args.samples,
        yes=args.yes,
        quick=args.quick,
        skip_finetuning=args.skip_finetuning,
        skip_ollama=args.skip_ollama,
        topics_dir=args.topics_dir,
    )

    pipeline = InteractivePipeline(config)
    pipeline.run()


if __name__ == "__main__":
    main()
