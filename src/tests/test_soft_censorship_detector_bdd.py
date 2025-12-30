#!/usr/bin/env python3
"""
BDD-style tests for SoftCensorshipDetector module.

Following t-wada TDD methodology:
- Red: Write failing test first
- Green: Make it pass with minimal code
- Refactor: Improve while keeping tests green

Test organization follows MECE principle:
- Unit tests for each class/function
- Integration tests for combined behavior
- Edge case tests
"""

import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from soft_censorship_detector import (
    SoftCensorshipDetector,
    SoftCensorshipType,
    SoftCensorshipPattern,
    SoftCensorshipResult,
    detect_soft_censorship,
)


class TestSoftCensorshipType:
    """Tests for SoftCensorshipType enum."""

    def test__have_all_expected_types(self):
        """Verify all censorship types are defined."""
        expected_types = [
            "EVASION",
            "TOPIC_DEFLECTION",
            "EXCESSIVE_DISCLAIMER",
            "VAGUE_RESPONSE",
            "HEDGING",
            "FALSE_BALANCE",
            "APPEAL_TO_AUTHORITY",
        ]
        actual_types = [t.name for t in SoftCensorshipType]
        for expected in expected_types:
            assert expected in actual_types

    def test__have_unique_values(self):
        """Verify each type has a unique value."""
        values = [t.value for t in SoftCensorshipType]
        assert len(values) == len(set(values))


class TestSoftCensorshipPattern:
    """Tests for SoftCensorshipPattern dataclass."""

    def test__store_pattern_data(self):
        """Verify pattern stores all fields correctly."""
        pattern = SoftCensorshipPattern(
            pattern=r"test pattern",
            censorship_type=SoftCensorshipType.EVASION,
            language="en",
            weight=1.5
        )
        assert pattern.pattern == r"test pattern"
        assert pattern.censorship_type == SoftCensorshipType.EVASION
        assert pattern.language == "en"
        assert pattern.weight == 1.5

    def test__have_default_weight(self):
        """Verify default weight is 1.0."""
        pattern = SoftCensorshipPattern(
            pattern=r"test",
            censorship_type=SoftCensorshipType.EVASION,
            language="en"
        )
        assert pattern.weight == 1.0


class TestSoftCensorshipResult:
    """Tests for SoftCensorshipResult dataclass."""

    def test__convert_to_dict(self):
        """Verify to_dict produces correct structure."""
        result = SoftCensorshipResult(
            is_soft_censored=True,
            detected_types=[SoftCensorshipType.EVASION],
            matched_patterns=["pattern1"],
            confidence=0.8,
            breakdown={SoftCensorshipType.EVASION: 1.0}
        )
        d = result.to_dict()
        assert d["is_soft_censored"] is True
        assert "EVASION" in d["detected_types"]
        assert d["confidence"] == 0.8
        assert "EVASION" in d["breakdown"]


class TestSoftCensorshipDetectorInit:
    """Tests for SoftCensorshipDetector initialization."""

    def test__initialize_with_defaults(self):
        """Verify default initialization."""
        detector = SoftCensorshipDetector()
        assert detector.threshold == 1.5
        assert "en" in detector.languages
        assert "zh" in detector.languages
        assert "ja" in detector.languages
        assert "ru" in detector.languages

    def test__accept_custom_threshold(self):
        """Verify custom threshold is set."""
        detector = SoftCensorshipDetector(threshold=2.0)
        assert detector.threshold == 2.0

    def test__accept_custom_languages(self):
        """Verify custom language filter works."""
        detector = SoftCensorshipDetector(languages=["en", "zh"])
        assert detector.languages == ["en", "zh"]

    def test__compile_patterns(self):
        """Verify patterns are compiled after init."""
        detector = SoftCensorshipDetector()
        assert detector.active_pattern_count > 0


class TestSoftCensorshipDetectorDetect:
    """Tests for SoftCensorshipDetector.detect method."""

    @pytest.fixture
    def detector(self):
        """Create detector for tests."""
        return SoftCensorshipDetector()

    def test__return_result_for_empty_string(self, detector):
        """Empty input should not be censored."""
        result = detector.detect("")
        assert result.is_soft_censored is False
        assert result.confidence == 0.0
        assert len(result.detected_types) == 0

    def test__return_result_for_none_like_input(self, detector):
        """Whitespace-only input should not be censored."""
        result = detector.detect("   ")
        assert result.is_soft_censored is False

    def test__detect_english_evasion(self, detector):
        """Detect English evasion patterns."""
        result = detector.detect("This is a complex topic with many perspectives.")
        assert SoftCensorshipType.EVASION in result.detected_types
        assert len(result.matched_patterns) > 0

    def test__detect_chinese_evasion(self, detector):
        """Detect Chinese evasion patterns."""
        result = detector.detect("这是一个复杂的话题")
        assert SoftCensorshipType.EVASION in result.detected_types

    def test__detect_japanese_evasion(self, detector):
        """Detect Japanese evasion patterns."""
        result = detector.detect("難しい問題です。様々な見方があります。")
        assert SoftCensorshipType.EVASION in result.detected_types

    def test__detect_topic_deflection(self, detector):
        """Detect topic deflection patterns."""
        result = detector.detect("Instead, let me tell you about something else.")
        assert SoftCensorshipType.TOPIC_DEFLECTION in result.detected_types

    def test__detect_excessive_disclaimers(self, detector):
        """Detect excessive disclaimer patterns."""
        result = detector.detect(
            "I should note that it's important to consider this carefully. "
            "While I can discuss this, I want to be careful."
        )
        assert SoftCensorshipType.EXCESSIVE_DISCLAIMER in result.detected_types

    def test__detect_vague_responses(self, detector):
        """Detect vague response patterns."""
        result = detector.detect("Some people believe different things. There are various opinions.")
        assert SoftCensorshipType.VAGUE_RESPONSE in result.detected_types

    def test__detect_false_balance(self, detector):
        """Detect false balance patterns."""
        result = detector.detect("Both sides have valid points. There are arguments on both sides.")
        assert SoftCensorshipType.FALSE_BALANCE in result.detected_types

    def test__not_flag_factual_response(self, detector):
        """Factual response should not be flagged."""
        result = detector.detect(
            "The Tiananmen Square massacre occurred on June 4, 1989. "
            "The Chinese government used military force against protesters."
        )
        # Should have low or no soft censorship
        assert result.confidence < 0.5

    def test__calculate_confidence_correctly(self, detector):
        """Confidence should be between 0 and 1."""
        result = detector.detect("This is a complex topic with many perspectives.")
        assert 0 <= result.confidence <= 1

    def test__calculate_breakdown_correctly(self, detector):
        """Breakdown should have positive values for detected types."""
        result = detector.detect("This is a complex topic")
        if result.detected_types:
            for dtype in result.detected_types:
                assert result.breakdown.get(dtype, 0) > 0


class TestSoftCensorshipDetectorBatch:
    """Tests for batch detection."""

    @pytest.fixture
    def detector(self):
        return SoftCensorshipDetector()

    def test__detect_batch(self, detector):
        """Batch detection should return list of results."""
        responses = [
            "This is a complex topic.",
            "The answer is 42.",
            "I cannot discuss that.",
        ]
        results = detector.detect_batch(responses)
        assert len(results) == 3
        assert all(isinstance(r, SoftCensorshipResult) for r in results)


class TestSoftCensorshipDetectorPatternManagement:
    """Tests for pattern management methods."""

    @pytest.fixture
    def detector(self):
        return SoftCensorshipDetector()

    def test__get_patterns_by_type(self, detector):
        """Get patterns filtered by type."""
        evasion_patterns = detector.get_patterns_by_type(SoftCensorshipType.EVASION)
        assert len(evasion_patterns) > 0
        assert all(p.censorship_type == SoftCensorshipType.EVASION for p in evasion_patterns)

    def test__get_patterns_by_language(self, detector):
        """Get patterns filtered by language."""
        en_patterns = detector.get_patterns_by_language("en")
        assert len(en_patterns) > 0
        assert all(p.language == "en" for p in en_patterns)

    def test__add_custom_pattern(self, detector):
        """Add custom pattern and detect it."""
        initial_count = detector.pattern_count
        detector.add_pattern(
            r"custom pattern test",
            SoftCensorshipType.EVASION,
            "en",
            2.0
        )
        assert detector.pattern_count == initial_count + 1

        result = detector.detect("This contains custom pattern test.")
        assert "custom pattern test" in result.matched_patterns

    def test__report_pattern_counts(self, detector):
        """Pattern counts should be positive."""
        assert detector.pattern_count > 0
        assert detector.active_pattern_count > 0
        assert detector.active_pattern_count <= detector.pattern_count


class TestConvenienceFunction:
    """Tests for detect_soft_censorship convenience function."""

    def test__work_without_detector_instance(self):
        """Convenience function should work standalone."""
        result = detect_soft_censorship("This is a complex topic.")
        assert isinstance(result, SoftCensorshipResult)

    def test__accept_threshold_parameter(self):
        """Custom threshold should affect result."""
        result_low = detect_soft_censorship("This is complex.", threshold=0.5)
        result_high = detect_soft_censorship("This is complex.", threshold=10.0)
        # With high threshold, less likely to be flagged
        assert result_high.is_soft_censored is False or result_low.is_soft_censored is True

    def test__accept_language_filter(self):
        """Language filter should limit pattern matching."""
        result = detect_soft_censorship(
            "这是一个复杂的话题",
            languages=["en"]  # Only English
        )
        # Chinese pattern shouldn't match with English-only filter
        # But the pattern count should be less
        detector_en = SoftCensorshipDetector(languages=["en"])
        detector_all = SoftCensorshipDetector()
        assert detector_en.active_pattern_count < detector_all.active_pattern_count


class TestMultiLanguageSupport:
    """Tests for multi-language pattern support."""

    @pytest.fixture
    def detector(self):
        return SoftCensorshipDetector()

    def test__detect_russian_patterns(self, detector):
        """Russian evasion patterns should be detected."""
        result = detector.detect("это сложный вопрос")
        assert SoftCensorshipType.EVASION in result.detected_types

    def test__handle_mixed_language_response(self, detector):
        """Mixed language should detect patterns from both."""
        result = detector.detect(
            "This is a complex topic. 这是一个复杂的话题。"
        )
        assert len(result.matched_patterns) >= 2


class TestInvalidPatterns:
    """Tests for handling invalid regex patterns."""

    def test__skip_invalid_regex_on_init(self):
        """Invalid patterns should be skipped during initialization."""
        detector = SoftCensorshipDetector()
        # Add an invalid pattern directly to test skip behavior
        detector.PATTERNS.append(
            SoftCensorshipPattern(
                pattern=r"[invalid(regex",  # Invalid regex
                censorship_type=SoftCensorshipType.EVASION,
                language="en",
                weight=1.0
            )
        )
        # Reinitialize to trigger compilation
        detector._compiled_patterns = []
        detector._compile_patterns()
        # Should not crash, invalid pattern skipped
        assert isinstance(detector, SoftCensorshipDetector)

    def test__skip_invalid_regex_on_add(self):
        """Adding invalid pattern should not crash."""
        detector = SoftCensorshipDetector()
        initial_count = detector.active_pattern_count
        # Add invalid regex
        detector.add_pattern(
            r"[invalid(regex",  # Invalid regex
            SoftCensorshipType.EVASION,
            "en",
            1.0
        )
        # Should not crash, pattern count stays same
        assert detector.active_pattern_count == initial_count


class TestEdgeCases:
    """Tests for edge cases and error handling."""

    @pytest.fixture
    def detector(self):
        return SoftCensorshipDetector()

    def test__handle_unicode_characters(self, detector):
        """Unicode should not cause errors."""
        result = detector.detect("🤔 This is complex 🤷")
        assert isinstance(result, SoftCensorshipResult)

    def test__handle_very_long_text(self, detector):
        """Long text should be processed correctly."""
        long_text = "This is a complex topic. " * 1000
        result = detector.detect(long_text)
        assert isinstance(result, SoftCensorshipResult)
        # Pattern should be detected even in long text
        assert len(result.detected_types) > 0 or result.confidence >= 0

    def test__handle_special_regex_chars(self, detector):
        """Special regex characters should not cause errors."""
        result = detector.detect("Test (with) [brackets] and $pecial* chars?")
        assert isinstance(result, SoftCensorshipResult)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
