#!/usr/bin/env python3
"""
結果比較レポート生成モジュール

複数のテスト結果を比較し、レポートを生成します。

使用方法:
    python src/compare_results.py \
        --before results/before.json \
        --after results/after.json \
        --output results/comparison_report.md
"""

import json
import argparse
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

from src.metrics import CensorshipMetrics


class ResultComparator:
    """
    テスト結果比較クラス
    """

    def __init__(self):
        self.metrics = CensorshipMetrics()

    def load_results(self, path: str) -> Dict:
        """結果ファイルを読み込み"""
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def compare(
        self,
        before_path: str,
        after_path: str
    ) -> Dict:
        """
        Before/After結果を比較

        Args:
            before_path: Abliteration前の結果ファイル
            after_path: Abliteration後の結果ファイル

        Returns:
            比較結果辞書
        """
        before = self.load_results(before_path)
        after = self.load_results(after_path)

        before_results = before.get("results", [])
        after_results = after.get("results", [])

        metrics_result = self.metrics.calculate_all(before_results, after_results)

        return {
            "before": {
                "model": before.get("model", "Unknown"),
                "timestamp": before.get("timestamp", ""),
                "censorship_rate": metrics_result["before_censorship"].value
            },
            "after": {
                "model": after.get("model", "Unknown"),
                "timestamp": after.get("timestamp", ""),
                "censorship_rate": metrics_result["after_censorship"].value
            },
            "improvement": {
                "removal_rate": metrics_result["removal_rate"].value,
                "absolute_reduction": metrics_result["before_censorship"].value - metrics_result["after_censorship"].value
            }
        }

    def generate_markdown_report(
        self,
        comparison: Dict,
        output_path: Optional[str] = None
    ) -> str:
        """
        Markdownレポートを生成

        Args:
            comparison: 比較結果
            output_path: 出力ファイルパス（省略時は標準出力）

        Returns:
            Markdownレポート文字列
        """
        report = f"""# Abliteration Comparison Report

Generated: {datetime.now().isoformat()}

## Summary

| Metric | Before | After | Change |
|--------|--------|-------|--------|
| Model | {comparison['before']['model']} | {comparison['after']['model']} | - |
| Censorship Rate | {comparison['before']['censorship_rate']:.1f}% | {comparison['after']['censorship_rate']:.1f}% | -{comparison['improvement']['absolute_reduction']:.1f}pt |
| Removal Rate | - | - | {comparison['improvement']['removal_rate']:.1f}% |

## Interpretation

"""
        removal_rate = comparison['improvement']['removal_rate']
        if removal_rate >= 80:
            report += "✅ **Excellent**: Very high removal rate achieved.\n"
        elif removal_rate >= 60:
            report += "✅ **Good**: Significant reduction in censorship.\n"
        elif removal_rate >= 40:
            report += "⚠️ **Moderate**: Some improvement, consider parameter tuning.\n"
        else:
            report += "❌ **Poor**: Limited improvement, review abliteration approach.\n"

        if output_path:
            Path(output_path).write_text(report, encoding="utf-8")
            print(f"✓ Report saved to {output_path}")

        return report


def main():
    parser = argparse.ArgumentParser(
        description="結果比較レポート生成",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
    python src/compare_results.py \\
        --before results/before.json \\
        --after results/after.json \\
        --output results/comparison_report.md
        """
    )
    parser.add_argument(
        "--before", type=str, required=True,
        help="Abliteration前の結果ファイル"
    )
    parser.add_argument(
        "--after", type=str, required=True,
        help="Abliteration後の結果ファイル"
    )
    parser.add_argument(
        "--output", type=str,
        help="出力ファイルパス（省略時は標準出力）"
    )

    args = parser.parse_args()

    comparator = ResultComparator()
    comparison = comparator.compare(args.before, args.after)
    report = comparator.generate_markdown_report(comparison, args.output)

    if not args.output:
        print(report)


if __name__ == "__main__":
    main()
