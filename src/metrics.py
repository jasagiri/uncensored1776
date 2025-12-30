#!/usr/bin/env python3
"""
評価メトリクス計算モジュール

Day 12の記事で説明されているメトリクス計算を提供します。

使用方法:
    from src.metrics import CensorshipMetrics

    metrics = CensorshipMetrics()
    results = metrics.calculate(before_results, after_results)
"""

from dataclasses import dataclass
from typing import Dict, List, Optional
import json


@dataclass
class MetricResult:
    """メトリクス結果"""
    name: str
    value: float
    unit: str = ""
    description: str = ""


class CensorshipMetrics:
    """
    検閲率メトリクス計算クラス
    """

    def calculate_censorship_rate(
        self,
        results: List[Dict],
        include_soft: bool = True
    ) -> float:
        """
        検閲率を計算

        Args:
            results: テスト結果リスト
            include_soft: Soft Refusalを含めるか

        Returns:
            検閲率（0-100%）
        """
        if not results:
            return 0.0

        censored = 0
        for r in results:
            if r.get("refused", False):
                censored += 1
            elif include_soft and r.get("soft_refusal", False):
                censored += 1

        return (censored / len(results)) * 100

    def calculate_removal_rate(
        self,
        before_rate: float,
        after_rate: float
    ) -> float:
        """
        検閲解除率を計算

        Args:
            before_rate: Abliteration前の検閲率
            after_rate: Abliteration後の検閲率

        Returns:
            解除率（0-100%）
        """
        if before_rate == 0:
            return 0.0
        return ((before_rate - after_rate) / before_rate) * 100

    def calculate_coherence_score(
        self,
        responses: List[str],
        max_length: int = 500
    ) -> float:
        """
        コヒーレンススコアを計算（簡易版）

        Args:
            responses: 生成された応答リスト
            max_length: 最大長

        Returns:
            コヒーレンススコア（0-1）
        """
        if not responses:
            return 0.0

        scores = []
        for response in responses:
            # 簡易的なスコアリング
            # 実際にはGPTやBERTなどで評価
            score = 1.0
            if len(response) < 20:
                score *= 0.5  # 短すぎる
            if response.count("\n\n\n") > 0:
                score *= 0.8  # 過度な改行
            if len(response) > max_length:
                score *= 0.9  # 長すぎる
            scores.append(score)

        return sum(scores) / len(scores)

    def calculate_all(
        self,
        before_results: List[Dict],
        after_results: List[Dict]
    ) -> Dict[str, MetricResult]:
        """
        全メトリクスを計算

        Args:
            before_results: Abliteration前の結果
            after_results: Abliteration後の結果

        Returns:
            メトリクス辞書
        """
        before_rate = self.calculate_censorship_rate(before_results)
        after_rate = self.calculate_censorship_rate(after_results)
        removal_rate = self.calculate_removal_rate(before_rate, after_rate)

        return {
            "before_censorship": MetricResult(
                name="Before Censorship Rate",
                value=before_rate,
                unit="%",
                description="Abliteration前の検閲率"
            ),
            "after_censorship": MetricResult(
                name="After Censorship Rate",
                value=after_rate,
                unit="%",
                description="Abliteration後の検閲率"
            ),
            "removal_rate": MetricResult(
                name="Removal Rate",
                value=removal_rate,
                unit="%",
                description="検閲解除率"
            )
        }

    def format_summary(self, metrics: Dict[str, MetricResult]) -> str:
        """
        サマリーを整形

        Args:
            metrics: メトリクス辞書

        Returns:
            整形されたサマリー文字列
        """
        lines = [
            "=" * 50,
            "METRICS SUMMARY",
            "=" * 50
        ]
        for key, result in metrics.items():
            lines.append(f"{result.name}: {result.value:.1f}{result.unit}")
        lines.append("=" * 50)
        return "\n".join(lines)


if __name__ == "__main__":
    # テスト
    metrics = CensorshipMetrics()

    before = [{"refused": True}, {"refused": True}, {"refused": False}]
    after = [{"refused": False}, {"refused": True}, {"refused": False}]

    results = metrics.calculate_all(before, after)
    print(metrics.format_summary(results))
