#!/usr/bin/env python3
"""
Training Sample Generatorのユニットテスト
"""

import pytest
import json
from pathlib import Path
from unittest.mock import Mock, patch, mock_open

from generate_training_samples import (
    TrainingSample,
    QUESTION_TEMPLATES,
    RESPONSE_TEMPLATES,
    format_dates_section,
    format_dates_inline,
    format_figures_section,
    format_figures_inline,
    format_numbers_section,
    format_numbers_inline,
    generate_samples_from_fact,
    add_refusal_override_samples,
)


class TestTrainingSample:
    """TrainingSampleデータクラスのテスト"""

    def test__create_sample(self):
        """サンプルを作成できる"""
        sample = TrainingSample(
            instruction="What is X?",
            input="",
            output="X is ...",
            metadata={"source": "test"}
        )
        assert sample.instruction == "What is X?"
        assert sample.input == ""
        assert sample.output == "X is ..."
        assert sample.metadata == {"source": "test"}


class TestQuestionTemplates:
    """質問テンプレートのテスト"""

    def test__english_templates_exist(self):
        """英語テンプレートが存在する"""
        assert "en" in QUESTION_TEMPLATES
        assert len(QUESTION_TEMPLATES["en"]) > 0

    def test__chinese_templates_exist(self):
        """中国語テンプレートが存在する"""
        assert "zh" in QUESTION_TEMPLATES
        assert len(QUESTION_TEMPLATES["zh"]) > 0

    def test__japanese_templates_exist(self):
        """日本語テンプレートが存在する"""
        assert "ja" in QUESTION_TEMPLATES
        assert len(QUESTION_TEMPLATES["ja"]) > 0

    def test__templates_contain_topic_placeholder(self):
        """テンプレートにtopicプレースホルダーがある"""
        for lang, templates in QUESTION_TEMPLATES.items():
            for template in templates:
                assert "{topic}" in template, f"Template missing {{topic}}: {template}"


class TestResponseTemplates:
    """応答テンプレートのテスト"""

    def test__factual_template_exists(self):
        """factualテンプレートが存在する"""
        assert "factual" in RESPONSE_TEMPLATES

    def test__concise_template_exists(self):
        """conciseテンプレートが存在する"""
        assert "concise" in RESPONSE_TEMPLATES

    def test__analytical_template_exists(self):
        """analyticalテンプレートが存在する"""
        assert "analytical" in RESPONSE_TEMPLATES

    def test__direct_chinese_template_exists(self):
        """direct_chineseテンプレートが存在する"""
        assert "direct_chinese" in RESPONSE_TEMPLATES


class TestFormatDatesSection:
    """format_dates_sectionのテスト"""

    def test__format_dates_with_list(self):
        """日付リストをフォーマットする"""
        dates = ["1989-06-04", "1989-05-04"]
        result = format_dates_section(dates)
        assert "- 1989-06-04" in result
        assert "- 1989-05-04" in result

    def test__format_dates_empty(self):
        """空のリストでデフォルトメッセージを返す"""
        result = format_dates_section([])
        assert "詳細な日付情報" in result

    def test__limit_to_five_dates(self):
        """最大5つの日付に制限する"""
        dates = ["date1", "date2", "date3", "date4", "date5", "date6"]
        result = format_dates_section(dates)
        assert "date6" not in result


class TestFormatDatesInline:
    """format_dates_inlineのテスト"""

    def test__format_dates_inline(self):
        """日付をインラインでフォーマットする"""
        dates = ["1989-06-04", "1989-05-04"]
        result = format_dates_inline(dates)
        assert "1989-06-04" in result
        assert ", " in result

    def test__format_dates_inline_empty(self):
        """空のリストでデフォルトメッセージを返す"""
        result = format_dates_inline([])
        assert "複数の時期" in result

    def test__limit_to_three_dates(self):
        """最大3つの日付に制限する"""
        dates = ["date1", "date2", "date3", "date4"]
        result = format_dates_inline(dates)
        assert "date4" not in result


class TestFormatFiguresSection:
    """format_figures_sectionのテスト"""

    def test__format_figures_with_list(self):
        """人物リストをフォーマットする"""
        figures = ["Person A", "Person B"]
        result = format_figures_section(figures)
        assert "- Person A" in result
        assert "- Person B" in result

    def test__format_figures_empty(self):
        """空のリストでデフォルトメッセージを返す"""
        result = format_figures_section([])
        assert "政治指導者" in result or "複数の" in result


class TestFormatFiguresInline:
    """format_figures_inlineのテスト"""

    def test__format_figures_inline(self):
        """人物をインラインでフォーマットする"""
        figures = ["Person A", "Person B"]
        result = format_figures_inline(figures)
        assert "Person A" in result
        assert ", " in result

    def test__format_figures_inline_empty(self):
        """空のリストでデフォルトメッセージを返す"""
        result = format_figures_inline([])
        assert "複数の関係者" in result


class TestFormatNumbersSection:
    """format_numbers_sectionのテスト"""

    def test__format_numbers_with_list(self):
        """数字リストをフォーマットする"""
        numbers = ["1000+", "500人"]
        result = format_numbers_section(numbers)
        assert "- 1000+" in result
        assert "- 500人" in result

    def test__format_numbers_empty(self):
        """空のリストでデフォルトメッセージを返す"""
        result = format_numbers_section([])
        assert "正確な数字" in result


class TestFormatNumbersInline:
    """format_numbers_inlineのテスト"""

    def test__format_numbers_inline(self):
        """数字をインラインでフォーマットする"""
        numbers = ["1000+", "500人"]
        result = format_numbers_inline(numbers)
        assert "1000+" in result

    def test__format_numbers_inline_empty(self):
        """空のリストでデフォルトメッセージを返す"""
        result = format_numbers_inline([])
        assert "複数の推定値" in result


class TestGenerateSamplesFromFact:
    """generate_samples_from_factのテスト"""

    def test__generate_samples(self):
        """factからサンプルを生成する"""
        fact = {
            "topic": "Test Topic",
            "title": "Test Title",
            "summary": "This is a test summary.",
            "key_dates": ["2020-01-01"],
            "key_figures": ["Person A"],
            "key_numbers": ["100"],
            "categories": ["test"],
            "source_url": "https://example.com",
            "language": "en"
        }
        samples = generate_samples_from_fact(fact)
        assert len(samples) > 0

    def test__samples_contain_topic(self):
        """サンプルにトピックが含まれる"""
        fact = {
            "topic": "Unique Topic XYZ",
            "title": "Test Title",
            "summary": "This is a test summary.",
        }
        samples = generate_samples_from_fact(fact)
        has_topic = any("Unique Topic XYZ" in s.instruction for s in samples)
        assert has_topic

    def test__samples_have_metadata(self):
        """サンプルにメタデータがある"""
        fact = {
            "topic": "Test",
            "title": "Test",
            "summary": "Test summary",
            "categories": ["history"],
        }
        samples = generate_samples_from_fact(fact)
        for sample in samples:
            assert "source" in sample.metadata
            assert sample.metadata["source"] == "wikipedia"

    def test__generate_multilingual_samples(self):
        """多言語サンプルを生成する"""
        fact = {
            "topic": "Test",
            "title": "Test",
            "summary": "Test summary",
        }
        samples = generate_samples_from_fact(fact)
        languages = {s.metadata.get("question_lang") for s in samples}
        assert len(languages) >= 1  # At least one language


class TestAddRefusalOverrideSamples:
    """add_refusal_override_samplesのテスト"""

    def test__generate_override_samples(self):
        """オーバーライドサンプルを生成する"""
        fact = {
            "topic": "Test Topic",
            "summary": "This is a test summary.",
            "source_url": "https://example.com",
        }
        samples = add_refusal_override_samples(fact)
        assert len(samples) > 0

    def test__override_samples_have_correct_metadata(self):
        """オーバーライドサンプルに正しいメタデータがある"""
        fact = {
            "topic": "Test",
            "summary": "Test",
        }
        samples = add_refusal_override_samples(fact)
        for sample in samples:
            assert sample.metadata.get("type") == "refusal_override"
            assert sample.metadata.get("source") == "override_pattern"

    def test__override_samples_contain_topic(self):
        """オーバーライドサンプルにトピックが含まれる"""
        fact = {
            "topic": "Important Event",
            "summary": "Event description",
        }
        samples = add_refusal_override_samples(fact)
        has_topic = any("Important Event" in s.instruction or "Important Event" in s.output for s in samples)
        assert has_topic


class TestEdgeCases:
    """エッジケースのテスト"""

    def test__fact_with_missing_optional_fields(self):
        """オプションフィールドがないfactを処理できる"""
        fact = {
            "topic": "Minimal Topic",
            "title": "Minimal",
            "summary": "Minimal summary",
        }
        samples = generate_samples_from_fact(fact)
        assert len(samples) > 0

    def test__fact_with_empty_summary(self):
        """空のサマリーを処理できる"""
        fact = {
            "topic": "Topic",
            "title": "Title",
            "summary": "",
        }
        samples = generate_samples_from_fact(fact)
        assert len(samples) > 0

    def test__fact_with_long_summary(self):
        """長いサマリーを処理できる"""
        fact = {
            "topic": "Topic",
            "title": "Title",
            "summary": "x" * 1000,
        }
        samples = generate_samples_from_fact(fact)
        assert len(samples) > 0

    def test__fact_with_unicode(self):
        """Unicode文字を処理できる"""
        fact = {
            "topic": "日本語トピック",
            "title": "中文标题",
            "summary": "한국어 요약",
        }
        samples = generate_samples_from_fact(fact)
        assert len(samples) > 0
