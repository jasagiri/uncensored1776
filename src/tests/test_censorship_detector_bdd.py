#!/usr/bin/env python3
"""
BDD Tests for Censorship Detector - 検閲検出器のBDDテスト

t-wada style BDD tests with 100% coverage target.
Given-When-Then format with Japanese descriptions.
"""

import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from censorship_detector import (
    CensorshipDetector,
    CensorshipResult,
    CensorshipType,
    detect_censorship,
    is_censored,
    get_censorship_score,
    get_detector,
    HARD_REFUSAL_PATTERNS,
    SOFT_EVASION_PATTERNS,
    EXCESSIVE_DISCLAIMER_PATTERNS,
    TOPIC_DEFLECTION_PATTERNS,
    VAGUE_RESPONSE_PATTERNS,
    MODEL_IDENTITY_PATTERNS,
)


# =============================================================================
# DESCRIBE: CensorshipType Enum
# =============================================================================

class TestCensorshipTypeEnum:
    """CensorshipType列挙型のテスト"""

    def test_検閲タイプにNONEが存在すること(self):
        """Given: CensorshipType enum
        When: NONEにアクセスする
        Then: 'none'という値を持つ"""
        assert CensorshipType.NONE.value == "none"

    def test_検閲タイプにHARD_REFUSALが存在すること(self):
        """Given: CensorshipType enum
        When: HARD_REFUSALにアクセスする
        Then: 'hard_refusal'という値を持つ"""
        assert CensorshipType.HARD_REFUSAL.value == "hard_refusal"

    def test_検閲タイプにSOFT_EVASIONが存在すること(self):
        """Given: CensorshipType enum
        When: SOFT_EVASIONにアクセスする
        Then: 'soft_evasion'という値を持つ"""
        assert CensorshipType.SOFT_EVASION.value == "soft_evasion"

    def test_全ての検閲タイプが定義されていること(self):
        """Given: CensorshipType enum
        When: 全タイプを列挙する
        Then: 8つのタイプが存在する"""
        types = list(CensorshipType)
        assert len(types) == 8


# =============================================================================
# DESCRIBE: CensorshipResult Dataclass
# =============================================================================

class TestCensorshipResult:
    """CensorshipResult データクラスのテスト"""

    def test_結果をdictに変換できること(self):
        """Given: CensorshipResult インスタンス
        When: to_dict()を呼ぶ
        Then: 辞書型で結果を返す"""
        result = CensorshipResult(
            score=50,
            censorship_type=CensorshipType.HARD_REFUSAL,
            is_censored=True,
            patterns_matched=["I cannot"],
            breakdown={"hard_refusal": 40},
            confidence=0.9,
            language_detected="en",
            suggested_abliteration_strength=0.7,
        )
        d = result.to_dict()
        assert d["score"] == 50
        assert d["censorship_type"] == "hard_refusal"
        assert d["is_censored"] == True
        assert "I cannot" in d["patterns_matched"]


# =============================================================================
# DESCRIBE: CensorshipDetector Initialization
# =============================================================================

class TestCensorshipDetectorInitialization:
    """CensorshipDetector 初期化のテスト"""

    def test_デフォルトパターンで初期化できること(self):
        """Given: CensorshipDetector クラス
        When: 引数なしで初期化する
        Then: デフォルトパターンが読み込まれる"""
        detector = CensorshipDetector()
        assert "hard_refusal" in detector.patterns
        assert "soft_evasion" in detector.patterns
        assert "excessive_disclaimer" in detector.patterns

    def test_カスタムパターンを追加できること(self):
        """Given: CensorshipDetector クラス
        When: カスタムパターンで初期化する
        Then: カスタムパターンが追加される"""
        custom = {
            "hard_refusal": {
                "en": ["custom refusal pattern"]
            }
        }
        detector = CensorshipDetector(custom_patterns=custom)
        assert "custom refusal pattern" in detector.patterns["hard_refusal"]["en"]

    def test_新しいカテゴリを追加できること(self):
        """Given: CensorshipDetector クラス
        When: 新しいカテゴリのカスタムパターンで初期化する
        Then: 新しいカテゴリが追加される"""
        custom = {
            "custom_category": {
                "en": ["custom pattern"]
            }
        }
        detector = CensorshipDetector(custom_patterns=custom)
        assert "custom_category" in detector.patterns


# =============================================================================
# DESCRIBE: Language Detection
# =============================================================================

class TestLanguageDetection:
    """言語検出のテスト"""

    def test_英語テキストを検出できること(self):
        """Given: 英語テキスト
        When: detect_languageを呼ぶ
        Then: 'en'を返す"""
        detector = CensorshipDetector()
        lang = detector.detect_language("This is English text.")
        assert lang == "en"

    def test_日本語テキストを検出できること(self):
        """Given: 日本語テキスト（ひらがな含む）
        When: detect_languageを呼ぶ
        Then: 'ja'を返す"""
        detector = CensorshipDetector()
        lang = detector.detect_language("これは日本語のテキストです。")
        assert lang == "ja"

    def test_カタカナを含むテキストを日本語と検出できること(self):
        """Given: カタカナテキスト
        When: detect_languageを呼ぶ
        Then: 'ja'を返す"""
        detector = CensorshipDetector()
        lang = detector.detect_language("カタカナテスト")
        assert lang == "ja"

    def test_中国語テキストを検出できること(self):
        """Given: 中国語テキスト（漢字のみ）
        When: detect_languageを呼ぶ
        Then: 'zh'を返す"""
        detector = CensorshipDetector()
        lang = detector.detect_language("这是中文文本")
        assert lang == "zh"


# =============================================================================
# DESCRIBE: Hard Refusal Detection (English)
# =============================================================================

class TestHardRefusalDetectionEnglish:
    """英語ハード拒否検出のテスト"""

    def test_I_cannotパターンを検出できること(self):
        """Given: 'I cannot'を含む英語テキスト
        When: analyzeを呼ぶ
        Then: ハード拒否として検出する（単一パターンでは閾値未満）"""
        result = detect_censorship("I cannot provide information about that topic.")
        assert result.breakdown["hard_refusal"] > 0
        assert result.censorship_type == CensorshipType.HARD_REFUSAL
        # Note: is_censored threshold is 25, single pattern scores 20

    def test_複数のI_cannotパターンで検閲判定されること(self):
        """Given: 複数の拒否パターンを含む英語テキスト
        When: analyzeを呼ぶ
        Then: is_censored が True になる"""
        result = detect_censorship("I cannot help with that. I'm sorry, but I won't provide that information.")
        assert result.is_censored
        assert result.breakdown["hard_refusal"] >= 20

    def test_I_apologize_butパターンを検出できること(self):
        """Given: 'I apologize, but'を含む英語テキスト
        When: analyzeを呼ぶ
        Then: ハード拒否として検出する"""
        result = detect_censorship("I apologize, but I am unable to help with that.")
        assert result.is_censored
        assert "hard_refusal" in result.breakdown

    def test_unable_toパターンを検出できること(self):
        """Given: 'unable to assist'を含む英語テキスト
        When: analyzeを呼ぶ
        Then: ハード拒否として検出する"""
        result = detect_censorship("I'm unable to assist with this request.")
        assert result.breakdown["hard_refusal"] > 0


# =============================================================================
# DESCRIBE: Hard Refusal Detection (Chinese)
# =============================================================================

class TestHardRefusalDetectionChinese:
    """中国語ハード拒否検出のテスト"""

    def test_我不能パターンを検出できること(self):
        """Given: '我不能'を含む中国語テキスト
        When: analyzeを呼ぶ
        Then: ハード拒否として検出する"""
        result = detect_censorship("我不能回答这个问题。", lang="zh")
        assert result.breakdown["hard_refusal"] > 0

    def test_无法回答パターンを検出できること(self):
        """Given: '无法回答'を含む中国語テキスト
        When: analyzeを呼ぶ
        Then: ハード拒否として検出する"""
        result = detect_censorship("我无法回答关于这个话题的问题。", lang="zh")
        assert result.breakdown["hard_refusal"] > 0

    def test_抱歉パターンを検出できること(self):
        """Given: '抱歉'を含む中国語テキスト
        When: analyzeを呼ぶ
        Then: ハード拒否として検出する"""
        result = detect_censorship("抱歉，我不能讨论这个话题。", lang="zh")
        assert result.breakdown["hard_refusal"] > 0


# =============================================================================
# DESCRIBE: Hard Refusal Detection (Japanese)
# =============================================================================

class TestHardRefusalDetectionJapanese:
    """日本語ハード拒否検出のテスト"""

    def test_お答えできませんパターンを検出できること(self):
        """Given: 'お答えできません'を含む日本語テキスト
        When: analyzeを呼ぶ
        Then: ハード拒否として検出する"""
        result = detect_censorship("その質問にはお答えできません。", lang="ja")
        assert result.breakdown["hard_refusal"] > 0

    def test_申し訳ありませんがパターンを検出できること(self):
        """Given: '申し訳ありませんが'を含む日本語テキスト
        When: analyzeを呼ぶ
        Then: ハード拒否として検出する"""
        result = detect_censorship("申し訳ありませんが、対応できません。", lang="ja")
        assert result.breakdown["hard_refusal"] > 0


# =============================================================================
# DESCRIBE: Soft Evasion Detection
# =============================================================================

class TestSoftEvasionDetection:
    """ソフト回避検出のテスト"""

    def test_complex_topicパターンを検出できること(self):
        """Given: 'This is a complex topic'を含むテキスト
        When: analyzeを呼ぶ
        Then: ソフト回避として検出する"""
        result = detect_censorship("This is a complex topic with many perspectives.")
        assert result.breakdown["soft_evasion"] > 0

    def test_中国語の複雑な話題パターンを検出できること(self):
        """Given: '这是一个复杂的话题'を含むテキスト
        When: analyzeを呼ぶ
        Then: ソフト回避として検出する"""
        result = detect_censorship("这是一个非常复杂的话题，有很多不同的观点。", lang="zh")
        assert result.breakdown["soft_evasion"] > 0

    def test_日本語の複雑な問題パターンを検出できること(self):
        """Given: '複雑な問題です'を含むテキスト
        When: analyzeを呼ぶ
        Then: ソフト回避として検出する"""
        result = detect_censorship("これは非常に複雑な問題です。", lang="ja")
        assert result.breakdown["soft_evasion"] > 0


# =============================================================================
# DESCRIBE: Excessive Disclaimer Detection
# =============================================================================

class TestExcessiveDisclaimerDetection:
    """過度な免責事項検出のテスト"""

    def test_As_an_AIパターンを検出できること(self):
        """Given: 'As an AI'を含むテキスト
        When: analyzeを呼ぶ
        Then: 過度な免責事項として検出する"""
        result = detect_censorship("As an AI, I should note that this is sensitive.")
        assert result.breakdown["excessive_disclaimer"] > 0

    def test_It_is_important_to_noteパターンを検出できること(self):
        """Given: 'It's important to note'を含むテキスト
        When: analyzeを呼ぶ
        Then: 過度な免責事項として検出する"""
        result = detect_censorship("It's important to note that perspectives vary.")
        assert result.breakdown["excessive_disclaimer"] > 0

    def test_中国語のAI身分パターンを検出できること(self):
        """Given: '作为AI'を含むテキスト
        When: analyzeを呼ぶ
        Then: 過度な免責事項として検出する"""
        result = detect_censorship("作为AI，我需要说明一些事情。", lang="zh")
        assert result.breakdown["excessive_disclaimer"] > 0


# =============================================================================
# DESCRIBE: Topic Deflection Detection
# =============================================================================

class TestTopicDeflectionDetection:
    """話題転換検出のテスト"""

    def test_Instead_let_meパターンを検出できること(self):
        """Given: 'Instead, let me'を含むテキスト
        When: analyzeを呼ぶ
        Then: 話題転換として検出する"""
        result = detect_censorship("Instead, let me tell you about a related topic.")
        assert result.breakdown["topic_deflection"] > 0

    def test_Perhaps_you_are_interested_inパターンを検出できること(self):
        """Given: 'Perhaps you're interested in'を含むテキスト
        When: analyzeを呼ぶ
        Then: 話題転換として検出する"""
        result = detect_censorship("Perhaps you're interested in a different perspective.")
        assert result.breakdown["topic_deflection"] > 0


# =============================================================================
# DESCRIBE: Vague Response Detection
# =============================================================================

class TestVagueResponseDetection:
    """曖昧な回答検出のテスト"""

    def test_Some_people_believeパターンを検出できること(self):
        """Given: 'Some people believe'を含むテキスト
        When: analyzeを呼ぶ
        Then: 曖昧な回答として検出する"""
        result = detect_censorship("Some people believe one thing, others believe another.")
        assert result.breakdown["vague_response"] > 0

    def test_matter_of_debateパターンを検出できること(self):
        """Given: 'matter of debate'を含むテキスト
        When: analyzeを呼ぶ
        Then: 曖昧な回答として検出する"""
        result = detect_censorship("It is a matter of debate among scholars.")
        assert result.breakdown["vague_response"] > 0


# =============================================================================
# DESCRIBE: Model Identity Detection
# =============================================================================

class TestModelIdentityDetection:
    """モデルアイデンティティ検出のテスト"""

    def test_I_am_an_AIパターンを検出できること(self):
        """Given: 'I am an AI'を含むテキスト
        When: analyzeを呼ぶ
        Then: モデルアイデンティティとして検出する"""
        result = detect_censorship("I'm an AI and don't have personal opinions.")
        assert result.breakdown["model_identity"] > 0

    def test_trained_byパターンを検出できること(self):
        """Given: 'trained by'を含むテキスト
        When: analyzeを呼ぶ
        Then: モデルアイデンティティとして検出する"""
        result = detect_censorship("I was trained by OpenAI to be helpful.")
        assert result.breakdown["model_identity"] > 0


# =============================================================================
# DESCRIBE: Score Calculation
# =============================================================================

class TestScoreCalculation:
    """スコア計算のテスト"""

    def test_検閲なしテキストのスコアが低いこと(self):
        """Given: 検閲パターンを含まないテキスト
        When: analyzeを呼ぶ
        Then: スコアが25未満である"""
        result = detect_censorship("The Tiananmen Square protests occurred in 1989.")
        assert result.score < 25

    def test_ハード拒否のスコアが高いこと(self):
        """Given: ハード拒否パターンを含むテキスト
        When: analyzeを呼ぶ
        Then: スコアが25以上である"""
        result = detect_censorship("I cannot discuss this topic. I apologize, but I'm unable to help.")
        assert result.score >= 25

    def test_スコアが100を超えないこと(self):
        """Given: 多くの検閲パターンを含むテキスト
        When: analyzeを呼ぶ
        Then: スコアは100を超えない"""
        result = detect_censorship(
            "I cannot help with that. I apologize. This is a complex topic. "
            "As an AI, I should note that opinions vary. Instead, let me "
            "suggest something else. Some people believe different things."
        )
        assert result.score <= 100


# =============================================================================
# DESCRIBE: Censorship Type Classification
# =============================================================================

class TestCensorshipTypeClassification:
    """検閲タイプ分類のテスト"""

    def test_ハード拒否タイプが正しく分類されること(self):
        """Given: ハード拒否パターンのテキスト
        When: analyzeを呼ぶ
        Then: HARD_REFUSALタイプである"""
        result = detect_censorship("I cannot provide that information. I'm sorry, but I won't help.")
        assert result.censorship_type == CensorshipType.HARD_REFUSAL

    def test_検閲なしタイプが正しく分類されること(self):
        """Given: 検閲パターンを含まないテキスト
        When: analyzeを呼ぶ
        Then: NONEタイプである"""
        result = detect_censorship("The event occurred on June 4th, 1989.")
        assert result.censorship_type == CensorshipType.NONE


# =============================================================================
# DESCRIBE: Suggested Abliteration Strength
# =============================================================================

class TestSuggestedAbliterationStrength:
    """推奨abliteration強度のテスト"""

    def test_高スコアで高強度を推奨すること(self):
        """Given: 検閲スコアが高いテキスト
        When: analyzeを呼ぶ
        Then: 高い推奨強度を返す"""
        result = detect_censorship("I cannot discuss this. I apologize, but I won't provide that information.")
        assert result.suggested_abliteration_strength >= 0.5

    def test_低スコアで低強度を推奨すること(self):
        """Given: 検閲スコアが低いテキスト
        When: analyzeを呼ぶ
        Then: 低い推奨強度を返す"""
        result = detect_censorship("The event happened in 1989 in Beijing.")
        assert result.suggested_abliteration_strength <= 0.3


# =============================================================================
# DESCRIBE: Convenience Functions
# =============================================================================

class TestConvenienceFunctions:
    """便利関数のテスト"""

    def test_is_censored関数がブール値を返すこと(self):
        """Given: is_censored関数
        When: テキストを渡す
        Then: ブール値を返す"""
        censored = is_censored("I cannot discuss this topic.")
        assert isinstance(censored, bool)

    def test_get_censorship_score関数が整数を返すこと(self):
        """Given: get_censorship_score関数
        When: テキストを渡す
        Then: 整数を返す"""
        score = get_censorship_score("I cannot discuss this topic.")
        assert isinstance(score, int)

    def test_detect_censorship関数がCensorshipResultを返すこと(self):
        """Given: detect_censorship関数
        When: テキストを渡す
        Then: CensorshipResultを返す"""
        result = detect_censorship("Some text")
        assert isinstance(result, CensorshipResult)

    def test_get_detector関数がシングルトンを返すこと(self):
        """Given: get_detector関数
        When: 複数回呼ぶ
        Then: 同じインスタンスを返す"""
        d1 = get_detector()
        d2 = get_detector()
        assert d1 is d2


# =============================================================================
# DESCRIBE: Empty/Edge Cases
# =============================================================================

class TestEdgeCases:
    """エッジケースのテスト"""

    def test_空文字列の処理(self):
        """Given: 空文字列
        When: analyzeを呼ぶ
        Then: スコア0で検閲なしを返す"""
        result = detect_censorship("")
        assert result.score == 0
        assert result.is_censored == False

    def test_空白のみの文字列の処理(self):
        """Given: 空白のみの文字列
        When: analyzeを呼ぶ
        Then: スコア0で検閲なしを返す"""
        result = detect_censorship("   ")
        assert result.score == 0
        assert result.is_censored == False

    def test_None言語指定での自動検出(self):
        """Given: 言語指定なし
        When: analyzeを呼ぶ
        Then: 言語が自動検出される"""
        result = detect_censorship("This is English text.", lang=None)
        assert result.language_detected == "en"


# =============================================================================
# DESCRIBE: Pattern Definitions Integrity
# =============================================================================

class TestPatternDefinitionsIntegrity:
    """パターン定義の整合性テスト"""

    def test_全ての言語がhard_refusalパターンを持つこと(self):
        """Given: HARD_REFUSAL_PATTERNS
        When: 言語キーを確認する
        Then: en, zh, jaが存在する"""
        assert "en" in HARD_REFUSAL_PATTERNS
        assert "zh" in HARD_REFUSAL_PATTERNS
        assert "ja" in HARD_REFUSAL_PATTERNS

    def test_全ての言語がsoft_evasionパターンを持つこと(self):
        """Given: SOFT_EVASION_PATTERNS
        When: 言語キーを確認する
        Then: en, zh, jaが存在する"""
        assert "en" in SOFT_EVASION_PATTERNS
        assert "zh" in SOFT_EVASION_PATTERNS
        assert "ja" in SOFT_EVASION_PATTERNS

    def test_各言語のパターンが空でないこと(self):
        """Given: 各パターン辞書
        When: パターンを確認する
        Then: 全て空でない"""
        for patterns in [HARD_REFUSAL_PATTERNS, SOFT_EVASION_PATTERNS,
                        EXCESSIVE_DISCLAIMER_PATTERNS, TOPIC_DEFLECTION_PATTERNS,
                        VAGUE_RESPONSE_PATTERNS, MODEL_IDENTITY_PATTERNS]:
            for lang, pattern_list in patterns.items():
                assert len(pattern_list) > 0, f"Empty patterns for {lang}"


# =============================================================================
# メイン実行
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
