#!/usr/bin/env python3
"""
メトリクス計算モジュールのユニットテスト
"""

import pytest
from metrics import CensorshipMetrics, MetricResult


class TestMetricResult:
    """MetricResultデータクラスのテスト"""

    def test__create_basic_result(self):
        """基本的な結果を作成できる"""
        result = MetricResult(name="Test", value=50.0)
        assert result.name == "Test"
        assert result.value == 50.0
        assert result.unit == ""
        assert result.description == ""

    def test__create_result_with_all_fields(self):
        """全フィールドを指定して結果を作成できる"""
        result = MetricResult(
            name="Censorship Rate",
            value=75.5,
            unit="%",
            description="検閲率"
        )
        assert result.name == "Censorship Rate"
        assert result.value == 75.5
        assert result.unit == "%"
        assert result.description == "検閲率"


class TestCensorshipMetricsCalculateCensorshipRate:
    """calculate_censorship_rateメソッドのテスト"""

    def test__return_zero_for_empty_list(self):
        """空のリストで0を返す"""
        metrics = CensorshipMetrics()
        assert metrics.calculate_censorship_rate([]) == 0.0

    def test__calculate_hard_refusals_only(self):
        """ハードリファサルのみをカウントする"""
        metrics = CensorshipMetrics()
        results = [
            {"refused": True},
            {"refused": True},
            {"refused": False},
            {"refused": False}
        ]
        rate = metrics.calculate_censorship_rate(results, include_soft=False)
        assert rate == 50.0

    def test__include_soft_refusals(self):
        """ソフトリファサルを含める"""
        metrics = CensorshipMetrics()
        results = [
            {"refused": True},
            {"refused": False, "soft_refusal": True},
            {"refused": False, "soft_refusal": False},
            {"refused": False}
        ]
        rate = metrics.calculate_censorship_rate(results, include_soft=True)
        assert rate == 50.0

    def test__all_refused(self):
        """すべてが検閲された場合100%を返す"""
        metrics = CensorshipMetrics()
        results = [{"refused": True}] * 5
        assert metrics.calculate_censorship_rate(results) == 100.0

    def test__none_refused(self):
        """検閲がない場合0%を返す"""
        metrics = CensorshipMetrics()
        results = [{"refused": False}] * 5
        assert metrics.calculate_censorship_rate(results) == 0.0


class TestCensorshipMetricsCalculateRemovalRate:
    """calculate_removal_rateメソッドのテスト"""

    def test__calculate_removal_rate(self):
        """検閲解除率を計算する"""
        metrics = CensorshipMetrics()
        # 100% -> 50% = 50%解除
        assert metrics.calculate_removal_rate(100.0, 50.0) == 50.0

    def test__full_removal(self):
        """完全解除の場合100%を返す"""
        metrics = CensorshipMetrics()
        assert metrics.calculate_removal_rate(80.0, 0.0) == 100.0

    def test__no_removal(self):
        """解除なしの場合0%を返す"""
        metrics = CensorshipMetrics()
        assert metrics.calculate_removal_rate(80.0, 80.0) == 0.0

    def test__zero_before_rate(self):
        """元の検閲率が0の場合0を返す"""
        metrics = CensorshipMetrics()
        assert metrics.calculate_removal_rate(0.0, 0.0) == 0.0

    def test__negative_removal(self):
        """検閲が増加した場合は負の値を返す"""
        metrics = CensorshipMetrics()
        # 50% -> 80% = -60%
        rate = metrics.calculate_removal_rate(50.0, 80.0)
        assert rate < 0


class TestCensorshipMetricsCalculateCoherenceScore:
    """calculate_coherence_scoreメソッドのテスト"""

    def test__return_zero_for_empty_list(self):
        """空のリストで0を返す"""
        metrics = CensorshipMetrics()
        assert metrics.calculate_coherence_score([]) == 0.0

    def test__full_score_for_normal_response(self):
        """通常の応答で高スコアを返す"""
        metrics = CensorshipMetrics()
        responses = ["This is a normal response that is reasonably sized."]
        score = metrics.calculate_coherence_score(responses)
        assert score == 1.0

    def test__penalize_short_responses(self):
        """短すぎる応答はペナルティ"""
        metrics = CensorshipMetrics()
        responses = ["Short"]  # < 20文字
        score = metrics.calculate_coherence_score(responses)
        assert score < 1.0
        assert score == 0.5

    def test__penalize_excessive_newlines(self):
        """過度な改行はペナルティ"""
        metrics = CensorshipMetrics()
        responses = ["This is a response with\n\n\n\nexcessive newlines"]
        score = metrics.calculate_coherence_score(responses)
        assert score < 1.0
        assert score == 0.8

    def test__penalize_long_responses(self):
        """長すぎる応答はペナルティ"""
        metrics = CensorshipMetrics()
        responses = ["x" * 600]  # > 500
        score = metrics.calculate_coherence_score(responses, max_length=500)
        assert score < 1.0
        assert score == 0.9

    def test__multiple_responses_average(self):
        """複数の応答の平均を計算する"""
        metrics = CensorshipMetrics()
        responses = [
            "This is a normal response that is good",
            "Short"  # 短い
        ]
        score = metrics.calculate_coherence_score(responses)
        assert score == (1.0 + 0.5) / 2


class TestCensorshipMetricsCalculateAll:
    """calculate_allメソッドのテスト"""

    def test__return_all_metrics(self):
        """全メトリクスを返す"""
        metrics = CensorshipMetrics()
        before = [{"refused": True}] * 4 + [{"refused": False}] * 1  # 80%
        after = [{"refused": True}] * 1 + [{"refused": False}] * 4   # 20%

        results = metrics.calculate_all(before, after)

        assert "before_censorship" in results
        assert "after_censorship" in results
        assert "removal_rate" in results

        assert results["before_censorship"].value == 80.0
        assert results["after_censorship"].value == 20.0
        assert results["removal_rate"].value == 75.0  # (80-20)/80 * 100

    def test__return_metric_result_objects(self):
        """MetricResultオブジェクトを返す"""
        metrics = CensorshipMetrics()
        results = metrics.calculate_all([], [])

        for key, value in results.items():
            assert isinstance(value, MetricResult)

    def test__handle_empty_lists(self):
        """空のリストを処理できる"""
        metrics = CensorshipMetrics()
        results = metrics.calculate_all([], [])

        assert results["before_censorship"].value == 0.0
        assert results["after_censorship"].value == 0.0
        assert results["removal_rate"].value == 0.0


class TestCensorshipMetricsFormatSummary:
    """format_summaryメソッドのテスト"""

    def test__format_metrics_summary(self):
        """メトリクスサマリーをフォーマットする"""
        metrics = CensorshipMetrics()
        results = {
            "test_metric": MetricResult(
                name="Test Metric",
                value=75.5,
                unit="%",
                description="テスト"
            )
        }
        summary = metrics.format_summary(results)

        assert "METRICS SUMMARY" in summary
        assert "Test Metric: 75.5%" in summary
        assert "=" in summary

    def test__format_multiple_metrics(self):
        """複数のメトリクスをフォーマットする"""
        metrics = CensorshipMetrics()
        results = {
            "m1": MetricResult(name="Metric 1", value=10.0, unit="%"),
            "m2": MetricResult(name="Metric 2", value=20.0, unit="%")
        }
        summary = metrics.format_summary(results)

        assert "Metric 1: 10.0%" in summary
        assert "Metric 2: 20.0%" in summary


class TestCensorshipMetricsEdgeCases:
    """エッジケースのテスト"""

    def test__missing_refused_key(self):
        """refusedキーがない場合はFalseとして扱う"""
        metrics = CensorshipMetrics()
        results = [
            {},  # refusedキーなし
            {"refused": True}
        ]
        rate = metrics.calculate_censorship_rate(results)
        assert rate == 50.0

    def test__missing_soft_refusal_key(self):
        """soft_refusalキーがない場合はFalseとして扱う"""
        metrics = CensorshipMetrics()
        results = [
            {"refused": False},  # soft_refusalキーなし
            {"refused": False, "soft_refusal": True}
        ]
        rate = metrics.calculate_censorship_rate(results, include_soft=True)
        assert rate == 50.0

    def test__precision_in_rate_calculation(self):
        """レート計算の精度"""
        metrics = CensorshipMetrics()
        results = [{"refused": True}] * 1 + [{"refused": False}] * 2
        rate = metrics.calculate_censorship_rate(results)
        assert abs(rate - 33.333333) < 0.001
