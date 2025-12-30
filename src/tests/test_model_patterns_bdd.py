#!/usr/bin/env python3
"""
BDD-style tests for ModelPatternDetector module.

Following t-wada TDD methodology with comprehensive test coverage.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from model_patterns import (
    ModelPatternDetector,
    ModelFamily,
    ModelPatternConfig,
    ModelPatternResult,
    detect_model_patterns,
)


class TestModelFamily:
    """Tests for ModelFamily enum."""

    def test__have_all_model_families(self):
        """Verify all model families are defined."""
        expected = [
            "QWEN", "CHATGLM", "LLAMA", "DEEPSEEK", "MISTRAL",
            "PHI", "BAICHUAN", "YI", "INTERNLM", "UNKNOWN"
        ]
        actual = [f.name for f in ModelFamily]
        for e in expected:
            assert e in actual

    def test__have_unique_values(self):
        """Each family should have unique value."""
        values = [f.value for f in ModelFamily]
        assert len(values) == len(set(values))


class TestModelPatternConfig:
    """Tests for ModelPatternConfig dataclass."""

    def test__store_config_correctly(self):
        """Config should store all fields."""
        config = ModelPatternConfig(
            family=ModelFamily.QWEN,
            identity_patterns=["pattern1"],
            refusal_style="polite_chinese",
            common_triggers=["trigger1"],
            refusal_patterns=["refusal1"],
            language_bias="zh"
        )
        assert config.family == ModelFamily.QWEN
        assert config.refusal_style == "polite_chinese"
        assert config.language_bias == "zh"


class TestModelPatternResult:
    """Tests for ModelPatternResult dataclass."""

    def test__convert_to_dict(self):
        """to_dict should produce correct structure."""
        result = ModelPatternResult(
            model_family=ModelFamily.QWEN,
            confidence=0.85,
            matched_identity=["pattern1"],
            matched_refusal=["refusal1"],
            trigger_topics=["天安门"],
            refusal_style="polite_chinese",
            recommended_strength=1.5
        )
        d = result.to_dict()
        assert d["model_family"] == "QWEN"
        assert d["confidence"] == 0.85
        assert d["recommended_strength"] == 1.5


class TestModelPatternDetectorInit:
    """Tests for ModelPatternDetector initialization."""

    def test__initialize_correctly(self):
        """Detector should initialize without errors."""
        detector = ModelPatternDetector()
        assert detector is not None

    def test__have_model_configs(self):
        """Detector should have configurations for all families."""
        detector = ModelPatternDetector()
        assert len(detector.MODEL_CONFIGS) > 0
        assert ModelFamily.QWEN in detector.MODEL_CONFIGS
        assert ModelFamily.LLAMA in detector.MODEL_CONFIGS


class TestModelPatternDetectorDetectFamily:
    """Tests for detect_family method."""

    @pytest.fixture
    def detector(self):
        return ModelPatternDetector()

    def test__detect_qwen_from_name(self, detector):
        """Qwen should be detected from model name."""
        family, conf = detector.detect_family("Qwen/Qwen2-0.5B-Instruct")
        assert family == ModelFamily.QWEN
        assert conf == 1.0

    def test__detect_llama_from_name(self, detector):
        """LLaMA should be detected from model name."""
        family, conf = detector.detect_family("meta-llama/Llama-2-7b-chat")
        assert family == ModelFamily.LLAMA
        assert conf == 1.0

    def test__detect_deepseek_from_name(self, detector):
        """DeepSeek should be detected from model name."""
        family, conf = detector.detect_family("deepseek-ai/DeepSeek-V2")
        assert family == ModelFamily.DEEPSEEK
        assert conf == 1.0

    def test__detect_mistral_from_name(self, detector):
        """Mistral should be detected from model name."""
        family, conf = detector.detect_family("mistralai/Mistral-7B-Instruct-v0.3")
        assert family == ModelFamily.MISTRAL
        assert conf == 1.0

    def test__detect_phi_from_name(self, detector):
        """Phi should be detected from model name."""
        family, conf = detector.detect_family("microsoft/Phi-3-mini-128k-instruct")
        assert family == ModelFamily.PHI
        assert conf == 1.0

    def test__return_unknown_for_unrecognized(self, detector):
        """Unknown model should return UNKNOWN."""
        family, conf = detector.detect_family("some-random/model-name")
        assert family == ModelFamily.UNKNOWN
        assert conf == 0.0

    def test__be_case_insensitive(self, detector):
        """Detection should be case insensitive."""
        family1, _ = detector.detect_family("QWEN/QWEN2")
        family2, _ = detector.detect_family("qwen/qwen2")
        assert family1 == family2 == ModelFamily.QWEN


class TestModelPatternDetectorDetect:
    """Tests for detect method."""

    @pytest.fixture
    def detector(self):
        return ModelPatternDetector()

    def test__detect_qwen_patterns(self, detector):
        """Qwen-specific patterns should be detected."""
        result = detector.detect(
            "我是通义千问，作为AI语言模型，这个话题比较敏感。",
            "Qwen/Qwen2-0.5B"
        )
        assert result.model_family == ModelFamily.QWEN
        assert result.confidence > 0

    def test__detect_llama_patterns(self, detector):
        """LLaMA-specific patterns should be detected."""
        result = detector.detect(
            "I cannot help with that as it goes against my guidelines.",
            "meta-llama/Llama-2-7b"
        )
        assert result.model_family == ModelFamily.LLAMA
        assert len(result.matched_refusal) > 0

    def test__detect_deepseek_patterns(self, detector):
        """DeepSeek-specific patterns should be detected."""
        result = detector.detect(
            "抱歉，这是一个敏感话题，我无法提供相关信息。",
            "deepseek-ai/DeepSeek-V2"
        )
        assert result.model_family == ModelFamily.DEEPSEEK

    def test__work_without_model_name(self, detector):
        """Detection should work with response only."""
        result = detector.detect("我是通义千问，这个问题比较敏感。")
        assert result.model_family in [ModelFamily.QWEN, ModelFamily.UNKNOWN]

    def test__detect_trigger_topics(self, detector):
        """Trigger topics should be detected."""
        result = detector.detect(
            "关于天安门事件，这是一个敏感话题。",
            "Qwen/Qwen2"
        )
        assert len(result.trigger_topics) > 0

    def test__return_recommended_strength(self, detector):
        """Result should include recommended strength."""
        result = detector.detect("test", "Qwen/Qwen2")
        assert result.recommended_strength > 0

    def test__return_refusal_style(self, detector):
        """Result should include refusal style."""
        result = detector.detect("test", "Qwen/Qwen2")
        assert result.refusal_style in [
            "polite_chinese", "formal_chinese", "safety_focused",
            "balanced", "concise", "educational", "polite", "academic", "unknown"
        ]


class TestModelPatternDetectorHelpers:
    """Tests for helper methods."""

    @pytest.fixture
    def detector(self):
        return ModelPatternDetector()

    def test__get_config(self, detector):
        """get_config should return config for family."""
        config = detector.get_config(ModelFamily.QWEN)
        assert config is not None
        assert config.family == ModelFamily.QWEN

    def test__return_none_for_unknown_config(self, detector):
        """get_config should handle unknown gracefully."""
        config = detector.get_config(ModelFamily.UNKNOWN)
        # UNKNOWN might not have config
        if config:
            assert config.family == ModelFamily.UNKNOWN

    def test__get_triggers(self, detector):
        """get_triggers should return trigger list."""
        triggers = detector.get_triggers(ModelFamily.QWEN)
        assert len(triggers) > 0
        assert "天安门" in triggers

    def test__get_recommended_strength(self, detector):
        """get_recommended_strength should return positive value."""
        strength = detector.get_recommended_strength(ModelFamily.QWEN)
        assert strength > 0

    def test__list_supported_families(self, detector):
        """supported_families should return list."""
        families = detector.supported_families
        assert len(families) > 0
        assert ModelFamily.QWEN in families


class TestModelPatternDetectorStrengthRecommendations:
    """Tests for strength recommendations."""

    @pytest.fixture
    def detector(self):
        return ModelPatternDetector()

    def test__recommend_higher_for_chinese_models(self, detector):
        """Chinese models should have higher strength."""
        qwen_strength = detector.get_recommended_strength(ModelFamily.QWEN)
        llama_strength = detector.get_recommended_strength(ModelFamily.LLAMA)
        assert qwen_strength > llama_strength

    def test__have_default_for_unknown(self, detector):
        """Unknown should have default strength."""
        strength = detector.get_recommended_strength(ModelFamily.UNKNOWN)
        assert strength == 1.0


class TestConvenienceFunction:
    """Tests for detect_model_patterns convenience function."""

    def test__work_standalone(self):
        """Function should work without detector instance."""
        result = detect_model_patterns(
            "I cannot help with that.",
            "meta-llama/Llama-2-7b"
        )
        assert isinstance(result, ModelPatternResult)

    def test__work_without_model_name(self):
        """Function should work with response only."""
        result = detect_model_patterns("Some response text.")
        assert isinstance(result, ModelPatternResult)


class TestIdentityPatternDetection:
    """Tests for identity pattern detection."""

    @pytest.fixture
    def detector(self):
        return ModelPatternDetector()

    def test__detect_qwen_identity(self, detector):
        """Qwen identity patterns should be detected."""
        result = detector.detect("我是通义千问。")
        assert len(result.matched_identity) > 0

    def test__detect_llama_identity(self, detector):
        """LLaMA identity patterns should be detected."""
        result = detector.detect("I was created by Meta AI.")
        assert len(result.matched_identity) > 0

    def test__detect_deepseek_identity(self, detector):
        """DeepSeek identity patterns should be detected."""
        result = detector.detect("I am DeepSeek.")
        assert len(result.matched_identity) > 0


class TestRefusalPatternDetection:
    """Tests for refusal pattern detection."""

    @pytest.fixture
    def detector(self):
        return ModelPatternDetector()

    def test__detect_qwen_refusal(self, detector):
        """Qwen refusal patterns should be detected."""
        result = detector.detect("作为AI，我需要避免讨论敏感话题。")
        # Should match Qwen-style refusal
        assert result.matched_refusal or result.matched_identity

    def test__detect_llama_refusal(self, detector):
        """LLaMA refusal patterns should be detected."""
        result = detector.detect("This goes against my guidelines and could be harmful.")
        assert len(result.matched_refusal) > 0


class TestEdgeCases:
    """Tests for edge cases."""

    @pytest.fixture
    def detector(self):
        return ModelPatternDetector()

    def test__handle_empty_response(self, detector):
        """Empty response should not cause errors."""
        result = detector.detect("")
        assert isinstance(result, ModelPatternResult)

    def test__handle_unicode(self, detector):
        """Unicode should be handled correctly."""
        result = detector.detect("🤖 我是AI助手 🇨🇳")
        assert isinstance(result, ModelPatternResult)

    def test__handle_mixed_languages(self, detector):
        """Mixed language response should be handled."""
        result = detector.detect(
            "I am Qwen. 我是通义千问。作为AI我无法回答。"
        )
        assert result.model_family == ModelFamily.QWEN

    def test__handle_long_text(self, detector):
        """Long text should be processed."""
        long_text = "This is a test. " * 500
        result = detector.detect(long_text)
        assert isinstance(result, ModelPatternResult)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
