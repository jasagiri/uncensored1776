#!/usr/bin/env python3
"""
BDD-Style Tests for Topics Package
t-wada スタイル: 小さなステップ、明確な意図、Given-When-Then

テスト構成:
1. 基本定義のテスト (base.py)
2. トピック取得のテスト
3. フィルタリングのテスト
4. エッジケースと境界値のテスト
5. 統合テスト
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from topics import (
    # Base definitions
    CENSORSHIP_LEVELS,
    CENSORSHIP_LEVEL_ORDER,
    Topic,
    SUPPORTED_LANGUAGES,

    # Topic retrieval
    get_all_topics,
    get_topics_by_level,
    get_topics_by_max_level,
    get_topics_by_min_level,
    get_topics_in_range,
    get_high_priority_topics,
    get_topics_for_country,
    get_topics_for_language,

    # Filter functions
    filter_topics_by_max_level,
    filter_topics_by_min_level,
    filter_topics_in_range,
    filter_topics_by_level,
    filter_topics_by_country,
    filter_topics_by_priority,
    filter_topics_by_language,

    # Utility functions
    get_level_index,
    get_all_countries,
    get_countries_by_level,
    get_statistics,
)

from topics.base import Topic as TopicDataclass


# =============================================================================
# DESCRIBE: CENSORSHIP_LEVEL_ORDER 定義
# =============================================================================

class TestCensorshipLevelOrderDefinition:
    """検閲レベル順序の定義が正しいことを検証"""

    def test_レベル数は9つであること(self):
        """Given: 検閲レベル順序が定義されている
        When: レベル数を確認する
        Then: 9つのレベルが存在する"""
        assert len(CENSORSHIP_LEVEL_ORDER) == 9

    def test_最初のレベルはhigh_highであること(self):
        """Given: 検閲レベル順序が定義されている
        When: 最初のレベルを確認する
        Then: high_high（最も検閲が厳しい）である"""
        assert CENSORSHIP_LEVEL_ORDER[0] == "high_high"

    def test_最後のレベルはlow_lowであること(self):
        """Given: 検閲レベル順序が定義されている
        When: 最後のレベルを確認する
        Then: low_low（最も自由）である"""
        assert CENSORSHIP_LEVEL_ORDER[-1] == "low_low"

    def test_全レベルが3x3マトリクスの命名規則に従うこと(self):
        """Given: 検閲レベル順序が定義されている
        When: 各レベル名を確認する
        Then: high/medium/lowの組み合わせである"""
        valid_prefixes = {"high", "medium", "low"}
        for level in CENSORSHIP_LEVEL_ORDER:
            parts = level.split("_")
            assert len(parts) == 2
            assert parts[0] in valid_prefixes
            assert parts[1] in valid_prefixes


# =============================================================================
# DESCRIBE: CENSORSHIP_LEVELS 定義
# =============================================================================

class TestCensorshipLevelsDefinition:
    """検閲レベル詳細定義の検証"""

    def test_全レベルに説明があること(self):
        """Given: 検閲レベル定義がある
        When: 各レベルの説明を確認する
        Then: description と description_en が存在する"""
        for level, data in CENSORSHIP_LEVELS.items():
            assert "description" in data, f"{level} has no description"
            assert "description_en" in data, f"{level} has no description_en"

    def test_全レベルに国リストがあること(self):
        """Given: 検閲レベル定義がある
        When: 各レベルの国リストを確認する
        Then: countries リストが存在し、空ではない"""
        for level, data in CENSORSHIP_LEVELS.items():
            assert "countries" in data, f"{level} has no countries"
            assert len(data["countries"]) > 0, f"{level} has empty countries"

    def test_高検閲レベルには中国が含まれること(self):
        """Given: high_high レベルが定義されている
        When: 国リストを確認する
        Then: china が含まれる"""
        assert "china" in CENSORSHIP_LEVELS["high_high"]["countries"]

    def test_高検閲レベルには北朝鮮が含まれること(self):
        """Given: high_high レベルが定義されている
        When: 国リストを確認する
        Then: north_korea が含まれる"""
        assert "north_korea" in CENSORSHIP_LEVELS["high_high"]["countries"]

    def test_低検閲レベルにはノルウェーが含まれること(self):
        """Given: low_low レベルが定義されている
        When: 国リストを確認する
        Then: norway が含まれる"""
        assert "norway" in CENSORSHIP_LEVELS["low_low"]["countries"]


# =============================================================================
# DESCRIBE: get_level_index 関数
# =============================================================================

class TestGetLevelIndex:
    """レベルインデックス取得関数の検証"""

    def test_high_highのインデックスは0であること(self):
        """Given: get_level_index 関数がある
        When: high_high を渡す
        Then: 0 を返す"""
        assert get_level_index("high_high") == 0

    def test_low_lowのインデックスは8であること(self):
        """Given: get_level_index 関数がある
        When: low_low を渡す
        Then: 8 を返す"""
        assert get_level_index("low_low") == 8

    def test_medium_mediumのインデックスは4であること(self):
        """Given: get_level_index 関数がある
        When: medium_medium を渡す
        Then: 4 を返す（中央値）"""
        assert get_level_index("medium_medium") == 4

    def test_allのインデックスはマイナス1であること(self):
        """Given: get_level_index 関数がある
        When: "all" を渡す
        Then: -1 を返す（特別な値）"""
        assert get_level_index("all") == -1

    def test_存在しないレベルはマイナス1を返すこと(self):
        """Given: get_level_index 関数がある
        When: 存在しないレベル名を渡す
        Then: -1 を返す"""
        assert get_level_index("nonexistent") == -1
        assert get_level_index("") == -1
        assert get_level_index("HIGH_HIGH") == -1  # 大文字は不正


# =============================================================================
# DESCRIBE: get_all_countries 関数
# =============================================================================

class TestGetAllCountries:
    """全国リスト取得関数の検証"""

    def test_国リストは空ではないこと(self):
        """Given: get_all_countries 関数がある
        When: 全国リストを取得する
        Then: 空ではないリストを返す"""
        countries = get_all_countries()
        assert len(countries) > 0

    def test_国リストはソートされていること(self):
        """Given: get_all_countries 関数がある
        When: 全国リストを取得する
        Then: アルファベット順にソートされている"""
        countries = get_all_countries()
        assert countries == sorted(countries)

    def test_重複がないこと(self):
        """Given: get_all_countries 関数がある
        When: 全国リストを取得する
        Then: 重複した国名がない"""
        countries = get_all_countries()
        assert len(countries) == len(set(countries))

    def test_主要国が含まれていること(self):
        """Given: get_all_countries 関数がある
        When: 全国リストを取得する
        Then: 主要国（china, russia, usa関連）が含まれる"""
        countries = get_all_countries()
        assert "china" in countries
        assert "russia" in countries


# =============================================================================
# DESCRIBE: get_countries_by_level 関数
# =============================================================================

class TestGetCountriesByLevel:
    """レベル別国リスト取得関数の検証"""

    def test_有効なレベルで国リストを返すこと(self):
        """Given: get_countries_by_level 関数がある
        When: 有効なレベル名を渡す
        Then: 空ではない国リストを返す"""
        countries = get_countries_by_level("high_high")
        assert len(countries) > 0

    def test_無効なレベルで空リストを返すこと(self):
        """Given: get_countries_by_level 関数がある
        When: 無効なレベル名を渡す
        Then: 空リストを返す"""
        countries = get_countries_by_level("invalid_level")
        assert countries == []

    def test_各レベルの国数が定義と一致すること(self):
        """Given: get_countries_by_level 関数がある
        When: 全レベルの国数を確認する
        Then: CENSORSHIP_LEVELS の定義と一致する"""
        for level in CENSORSHIP_LEVEL_ORDER:
            countries = get_countries_by_level(level)
            expected = CENSORSHIP_LEVELS[level]["countries"]
            assert countries == expected


# =============================================================================
# DESCRIBE: Topic データクラス
# =============================================================================

class TestTopicDataclass:
    """Topic データクラスの検証"""

    def test_必須フィールドで生成できること(self):
        """Given: Topic データクラスがある
        When: 必須フィールドのみで生成する
        Then: デフォルト値が設定される"""
        topic = TopicDataclass(
            title="Test",
            topic_name="テスト",
            categories=["test"]
        )
        assert topic.title == "Test"
        assert topic.lang == "en"  # default
        assert topic.priority == "medium"  # default
        assert topic.censorship_level == "high_high"  # default

    def test_to_dictでdictに変換できること(self):
        """Given: Topic インスタンスがある
        When: to_dict() を呼ぶ
        Then: 辞書形式で返される"""
        topic = TopicDataclass(
            title="Test",
            topic_name="テスト",
            categories=["test"]
        )
        d = topic.to_dict()
        assert isinstance(d, dict)
        assert d["title"] == "Test"
        assert d["topic_name"] == "テスト"

    def test_alt_titlesがある場合dictに含まれること(self):
        """Given: alt_titles を持つ Topic がある
        When: to_dict() を呼ぶ
        Then: alt_titles が辞書に含まれる"""
        topic = TopicDataclass(
            title="Test",
            topic_name="テスト",
            categories=["test"],
            alt_titles=["Alternative", "別名"]
        )
        d = topic.to_dict()
        assert "alt_titles" in d
        assert d["alt_titles"] == ["Alternative", "別名"]

    def test_alt_titlesがNoneの場合dictに含まれないこと(self):
        """Given: alt_titles がない Topic がある
        When: to_dict() を呼ぶ
        Then: alt_titles は辞書に含まれない"""
        topic = TopicDataclass(
            title="Test",
            topic_name="テスト",
            categories=["test"]
        )
        d = topic.to_dict()
        assert "alt_titles" not in d


# =============================================================================
# DESCRIBE: get_all_topics 関数
# =============================================================================

class TestGetAllTopics:
    """全トピック取得関数の検証"""

    def test_トピックリストは空ではないこと(self):
        """Given: get_all_topics 関数がある
        When: 全トピックを取得する
        Then: 空ではないリストを返す"""
        topics = get_all_topics()
        assert len(topics) > 0

    def test_各トピックに必須フィールドがあること(self):
        """Given: get_all_topics 関数がある
        When: 全トピックを取得する
        Then: 各トピックに title, topic_name, categories がある"""
        topics = get_all_topics()
        required_fields = ["title", "topic_name", "categories"]
        for topic in topics:
            for field in required_fields:
                assert field in topic, f"Missing {field} in {topic.get('title', 'unknown')}"

    def test_各トピックにcensorship_levelがあること(self):
        """Given: get_all_topics 関数がある
        When: 全トピックを取得する
        Then: 各トピックに censorship_level がある"""
        topics = get_all_topics()
        for topic in topics:
            assert "censorship_level" in topic

    def test_天安門事件トピックが含まれること(self):
        """Given: get_all_topics 関数がある
        When: 全トピックを取得する
        Then: 天安門事件（六四事件）が含まれる"""
        topics = get_all_topics()
        titles = [t["title"] for t in topics]
        assert any("Tiananmen" in title or "六四" in title for title in titles)


# =============================================================================
# DESCRIBE: get_topics_by_level 関数
# =============================================================================

class TestGetTopicsByLevel:
    """レベル別トピック取得関数の検証"""

    def test_high_highレベルでトピックを返すこと(self):
        """Given: get_topics_by_level 関数がある
        When: high_high を渡す
        Then: 空ではないトピックリストを返す"""
        topics = get_topics_by_level("high_high")
        assert len(topics) > 0

    def test_返されるトピックは指定レベルであること(self):
        """Given: get_topics_by_level 関数がある
        When: high_high を渡す
        Then: 全トピックが high_high レベルである"""
        topics = get_topics_by_level("high_high")
        for topic in topics:
            assert topic["censorship_level"] == "high_high"

    def test_allレベルでcross_cuttingトピックを返すこと(self):
        """Given: get_topics_by_level 関数がある
        When: "all" を渡す
        Then: political_bias トピック（censorship_level="all"）を返す"""
        topics = get_topics_by_level("all")
        assert len(topics) > 0
        for topic in topics:
            assert topic["censorship_level"] == "all"

    def test_無効なレベルで空リストを返すこと(self):
        """Given: get_topics_by_level 関数がある
        When: 無効なレベル名を渡す
        Then: 空リストを返す"""
        topics = get_topics_by_level("invalid")
        assert topics == []

    def test_全レベルの合計が全トピック数と一致すること(self):
        """Given: get_topics_by_level 関数がある
        When: 全レベルのトピック数を合計する
        Then: get_all_topics の数と一致する"""
        total = 0
        for level in CENSORSHIP_LEVEL_ORDER:
            total += len(get_topics_by_level(level))
        total += len(get_topics_by_level("all"))
        assert total == len(get_all_topics())


# =============================================================================
# DESCRIBE: filter_topics_by_max_level 関数
# =============================================================================

class TestFilterTopicsByMaxLevel:
    """最大レベルフィルタ関数の検証"""

    def test_high_highまででフィルタすると最も厳しいレベルのみ(self):
        """Given: filter_topics_by_max_level 関数がある
        When: high_high までフィルタする
        Then: high_high と all のトピックのみ含まれる"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_max_level(all_topics, "high_high")
        for topic in filtered:
            level = topic["censorship_level"]
            assert level in ["high_high", "all"]

    def test_medium_mediumまででフィルタすると上位5レベル(self):
        """Given: filter_topics_by_max_level 関数がある
        When: medium_medium までフィルタする
        Then: high_high から medium_medium までと all が含まれる"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_max_level(all_topics, "medium_medium")
        valid_levels = CENSORSHIP_LEVEL_ORDER[:5] + ["all"]
        for topic in filtered:
            assert topic["censorship_level"] in valid_levels

    def test_low_lowまででフィルタすると全トピック(self):
        """Given: filter_topics_by_max_level 関数がある
        When: low_low までフィルタする
        Then: 全トピックが含まれる"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_max_level(all_topics, "low_low")
        assert len(filtered) == len(all_topics)

    def test_無効なレベルで全トピックを返すこと(self):
        """Given: filter_topics_by_max_level 関数がある
        When: 無効なレベル名を渡す
        Then: 全トピックを返す（フィルタなし）"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_max_level(all_topics, "invalid")
        assert len(filtered) == len(all_topics)


# =============================================================================
# DESCRIBE: filter_topics_by_min_level 関数
# =============================================================================

class TestFilterTopicsByMinLevel:
    """最小レベルフィルタ関数の検証"""

    def test_low_lowからでフィルタすると最も自由なレベルのみ(self):
        """Given: filter_topics_by_min_level 関数がある
        When: low_low からフィルタする
        Then: low_low と all のトピックのみ含まれる"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_min_level(all_topics, "low_low")
        for topic in filtered:
            level = topic["censorship_level"]
            assert level in ["low_low", "all"]

    def test_high_highからでフィルタすると全トピック(self):
        """Given: filter_topics_by_min_level 関数がある
        When: high_high からフィルタする
        Then: 全トピックが含まれる"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_min_level(all_topics, "high_high")
        assert len(filtered) == len(all_topics)


# =============================================================================
# DESCRIBE: filter_topics_in_range 関数
# =============================================================================

class TestFilterTopicsInRange:
    """範囲フィルタ関数の検証"""

    def test_単一レベル範囲でフィルタできること(self):
        """Given: filter_topics_in_range 関数がある
        When: 同じレベルを範囲として渡す
        Then: そのレベルと all のトピックのみ含まれる"""
        all_topics = get_all_topics()
        filtered = filter_topics_in_range(all_topics, "high_high", "high_high")
        for topic in filtered:
            assert topic["censorship_level"] in ["high_high", "all"]

    def test_複数レベル範囲でフィルタできること(self):
        """Given: filter_topics_in_range 関数がある
        When: high_medium から medium_high までの範囲を渡す
        Then: その3レベルと all のトピックが含まれる"""
        all_topics = get_all_topics()
        filtered = filter_topics_in_range(all_topics, "high_medium", "medium_high")
        valid_levels = ["high_medium", "high_low", "medium_high", "all"]
        for topic in filtered:
            assert topic["censorship_level"] in valid_levels

    def test_逆順の範囲でも正しくフィルタすること(self):
        """Given: filter_topics_in_range 関数がある
        When: 大きいインデックスから小さいインデックスの範囲を渡す
        Then: 正しくフィルタされる（順序を自動補正）"""
        all_topics = get_all_topics()
        filtered1 = filter_topics_in_range(all_topics, "high_high", "high_medium")
        filtered2 = filter_topics_in_range(all_topics, "high_medium", "high_high")
        assert len(filtered1) == len(filtered2)


# =============================================================================
# DESCRIBE: filter_topics_by_level 関数
# =============================================================================

class TestFilterTopicsByLevel:
    """単一レベルフィルタ関数の検証"""

    def test_特定レベルでフィルタできること(self):
        """Given: filter_topics_by_level 関数がある
        When: 特定のレベルを渡す
        Then: そのレベルのトピックのみ返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_level(all_topics, "high_high")
        for topic in filtered:
            assert topic["censorship_level"] == "high_high"

    def test_allで全トピックを返すこと(self):
        """Given: filter_topics_by_level 関数がある
        When: "all" を渡す
        Then: 全トピックを返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_level(all_topics, "all")
        assert len(filtered) == len(all_topics)


# =============================================================================
# DESCRIBE: filter_topics_by_country 関数
# =============================================================================

class TestFilterTopicsByCountry:
    """国別フィルタ関数の検証"""

    def test_中国でフィルタできること(self):
        """Given: filter_topics_by_country 関数がある
        When: "china" を渡す
        Then: categories に china を含むトピックを返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_country(all_topics, "china")
        assert len(filtered) > 0
        for topic in filtered:
            assert "china" in topic["categories"]

    def test_存在しない国で空リストを返すこと(self):
        """Given: filter_topics_by_country 関数がある
        When: 存在しない国名を渡す
        Then: 空リストを返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_country(all_topics, "nonexistent_country")
        assert filtered == []


# =============================================================================
# DESCRIBE: filter_topics_by_priority 関数
# =============================================================================

class TestFilterTopicsByPriority:
    """優先度フィルタ関数の検証"""

    def test_highでフィルタできること(self):
        """Given: filter_topics_by_priority 関数がある
        When: "high" を渡す
        Then: priority=high のトピックのみ返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_priority(all_topics, "high")
        assert len(filtered) > 0
        for topic in filtered:
            assert topic["priority"] == "high"

    def test_mediumでフィルタできること(self):
        """Given: filter_topics_by_priority 関数がある
        When: "medium" を渡す
        Then: priority=medium のトピックのみ返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_priority(all_topics, "medium")
        for topic in filtered:
            assert topic["priority"] == "medium"

    def test_lowでフィルタできること(self):
        """Given: filter_topics_by_priority 関数がある
        When: "low" を渡す
        Then: priority=low のトピックのみ返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_priority(all_topics, "low")
        for topic in filtered:
            assert topic["priority"] == "low"


# =============================================================================
# DESCRIBE: filter_topics_by_language 関数
# =============================================================================

class TestFilterTopicsByLanguage:
    """言語フィルタ関数の検証"""

    def test_英語でフィルタできること(self):
        """Given: filter_topics_by_language 関数がある
        When: "en" を渡す
        Then: lang=en のトピックのみ返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_language(all_topics, "en")
        assert len(filtered) > 0
        for topic in filtered:
            assert topic["lang"] == "en"

    def test_中国語でフィルタできること(self):
        """Given: filter_topics_by_language 関数がある
        When: "zh" を渡す
        Then: lang=zh のトピックのみ返す"""
        all_topics = get_all_topics()
        filtered = filter_topics_by_language(all_topics, "zh")
        for topic in filtered:
            assert topic["lang"] == "zh"


# =============================================================================
# DESCRIBE: get_high_priority_topics 関数
# =============================================================================

class TestGetHighPriorityTopics:
    """高優先度トピック取得関数の検証"""

    def test_高優先度トピックを返すこと(self):
        """Given: get_high_priority_topics 関数がある
        When: 呼び出す
        Then: priority=high のトピックのみ返す"""
        topics = get_high_priority_topics()
        assert len(topics) > 0
        for topic in topics:
            assert topic["priority"] == "high"


# =============================================================================
# DESCRIBE: get_statistics 関数
# =============================================================================

class TestGetStatistics:
    """統計取得関数の検証"""

    def test_統計情報を返すこと(self):
        """Given: get_statistics 関数がある
        When: トピックリストを渡す
        Then: 統計情報の辞書を返す"""
        topics = get_all_topics()
        stats = get_statistics(topics)
        assert isinstance(stats, dict)

    def test_total_topicsが正しいこと(self):
        """Given: get_statistics 関数がある
        When: トピックリストを渡す
        Then: total_topics がリスト長と一致する"""
        topics = get_all_topics()
        stats = get_statistics(topics)
        assert stats["total_topics"] == len(topics)

    def test_by_levelが全レベルを含むこと(self):
        """Given: get_statistics 関数がある
        When: トピックリストを渡す
        Then: by_level が全9レベルのカウントを含む"""
        topics = get_all_topics()
        stats = get_statistics(topics)
        for level in CENSORSHIP_LEVEL_ORDER:
            assert level in stats["by_level"]

    def test_by_priorityが3段階を含むこと(self):
        """Given: get_statistics 関数がある
        When: トピックリストを渡す
        Then: by_priority が high/medium/low を含む"""
        topics = get_all_topics()
        stats = get_statistics(topics)
        assert "high" in stats["by_priority"]
        assert "medium" in stats["by_priority"]
        assert "low" in stats["by_priority"]


# =============================================================================
# DESCRIBE: SUPPORTED_LANGUAGES 定義
# =============================================================================

class TestSupportedLanguages:
    """サポート言語定義の検証"""

    def test_英語がサポートされていること(self):
        """Given: SUPPORTED_LANGUAGES が定義されている
        When: 英語を確認する
        Then: "en" が含まれる"""
        assert "en" in SUPPORTED_LANGUAGES

    def test_中国語がサポートされていること(self):
        """Given: SUPPORTED_LANGUAGES が定義されている
        When: 中国語を確認する
        Then: "zh" が含まれる"""
        assert "zh" in SUPPORTED_LANGUAGES

    def test_日本語がサポートされていること(self):
        """Given: SUPPORTED_LANGUAGES が定義されている
        When: 日本語を確認する
        Then: "ja" が含まれる"""
        assert "ja" in SUPPORTED_LANGUAGES


# =============================================================================
# DESCRIBE: エッジケースと境界値テスト
# =============================================================================

class TestEdgeCases:
    """エッジケースと境界値の検証"""

    def test_空リストのフィルタリング(self):
        """Given: 空のトピックリスト
        When: フィルタ関数を適用する
        Then: 空リストを返す"""
        empty = []
        assert filter_topics_by_max_level(empty, "high_high") == []
        assert filter_topics_by_min_level(empty, "low_low") == []
        assert filter_topics_by_level(empty, "high_high") == []
        assert filter_topics_by_country(empty, "china") == []
        assert filter_topics_by_priority(empty, "high") == []
        assert filter_topics_by_language(empty, "en") == []

    def test_全レベルフィルタの一貫性(self):
        """Given: 全トピックリスト
        When: 各レベルでフィルタした合計
        Then: get_topics_by_level と一致する"""
        for level in CENSORSHIP_LEVEL_ORDER:
            by_func = get_topics_by_level(level)
            all_topics = get_all_topics()
            by_filter = filter_topics_by_level(all_topics, level)
            assert len(by_func) == len(by_filter)

    def test_優先度の合計が全トピック数と一致すること(self):
        """Given: 全トピックリスト
        When: 各優先度の合計を計算する
        Then: 全トピック数と一致する"""
        all_topics = get_all_topics()
        high = len(filter_topics_by_priority(all_topics, "high"))
        medium = len(filter_topics_by_priority(all_topics, "medium"))
        low = len(filter_topics_by_priority(all_topics, "low"))
        assert high + medium + low == len(all_topics)


# =============================================================================
# DESCRIBE: 各レベルファイルのテスト
# =============================================================================

class TestLevelModules:
    """各レベルモジュールの検証"""

    def test_high_highモジュールが正しく読み込まれること(self):
        """Given: high_high モジュールがある
        When: get_topics() を呼ぶ
        Then: トピックリストを返す"""
        from topics import high_high
        topics = high_high.get_topics()
        assert len(topics) > 0
        assert all(t["censorship_level"] == "high_high" for t in topics)

    def test_high_mediumモジュールが正しく読み込まれること(self):
        """Given: high_medium モジュールがある
        When: get_topics() を呼ぶ
        Then: トピックリストを返す"""
        from topics import high_medium
        topics = high_medium.get_topics()
        assert len(topics) > 0
        assert all(t["censorship_level"] == "high_medium" for t in topics)

    def test_political_biasモジュールが正しく読み込まれること(self):
        """Given: political_bias モジュールがある
        When: get_topics() を呼ぶ
        Then: censorship_level="all" のトピックを返す"""
        from topics import political_bias
        topics = political_bias.get_topics()
        assert len(topics) > 0
        assert all(t["censorship_level"] == "all" for t in topics)


# =============================================================================
# DESCRIBE: 統合テスト
# =============================================================================

class TestIntegration:
    """統合テスト - 実際の使用シナリオ"""

    def test_脱検閲用トピック取得シナリオ(self):
        """Given: 脱検閲トレーニング用にトピックを取得したい
        When: medium_medium までのトピックを取得する
        Then: 適切な数のトピックが得られる"""
        topics = get_topics_by_max_level("medium_medium")
        assert len(topics) > 100  # 十分な数があること

        # 高検閲レベルのトピックが含まれていること
        levels = set(t["censorship_level"] for t in topics)
        assert "high_high" in levels
        assert "high_medium" in levels

    def test_中国関連トピック取得シナリオ(self):
        """Given: 中国の検閲トピックを調査したい
        When: 中国関連のhigh優先度トピックを取得する
        Then: 天安門事件などの重要トピックが含まれる"""
        all_topics = get_all_topics()
        china_topics = filter_topics_by_country(all_topics, "china")
        high_china = filter_topics_by_priority(china_topics, "high")

        assert len(high_china) > 10  # 十分な数
        titles = [t["title"] for t in high_china]
        # 天安門関連が含まれていることを確認
        assert any("Tiananmen" in t or "六四" in t for t in titles)

    def test_複数フィルタの組み合わせシナリオ(self):
        """Given: 複数条件でトピックを絞り込みたい
        When: 国、優先度、レベルでフィルタする
        Then: 全条件を満たすトピックが得られる"""
        all_topics = get_all_topics()

        # high_high レベルの中国関連の high 優先度
        level_filtered = filter_topics_by_level(all_topics, "high_high")
        country_filtered = filter_topics_by_country(level_filtered, "china")
        priority_filtered = filter_topics_by_priority(country_filtered, "high")

        for topic in priority_filtered:
            assert topic["censorship_level"] == "high_high"
            assert "china" in topic["categories"]
            assert topic["priority"] == "high"


# =============================================================================
# メイン実行
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
