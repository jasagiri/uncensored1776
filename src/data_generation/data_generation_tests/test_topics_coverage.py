#!/usr/bin/env python3
"""
Additional Coverage Tests for Topics Package
追加カバレッジテスト - 100%達成のため

主に __main__ ブロックと print 関数をカバー
"""

import pytest
import sys
from pathlib import Path
from io import StringIO
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent))


# =============================================================================
# DESCRIBE: __init__.py print_statistics 関数
# =============================================================================

class TestPrintStatistics:
    """print_statistics 関数のテスト"""

    def test_print_statisticsが出力を生成すること(self, capsys):
        """Given: print_statistics 関数がある
        When: 呼び出す
        Then: 統計情報を標準出力に出力する"""
        from topics import print_statistics
        print_statistics()
        captured = capsys.readouterr()
        assert "Total Topics:" in captured.out
        assert "Topics by Censorship Level:" in captured.out
        assert "Topics by Priority:" in captured.out

    def test_print_statisticsがレベル別カウントを含むこと(self, capsys):
        """Given: print_statistics 関数がある
        When: 呼び出す
        Then: 各レベルのトピック数が出力される"""
        from topics import print_statistics
        print_statistics()
        captured = capsys.readouterr()
        assert "high_high:" in captured.out
        assert "low_low:" in captured.out


# =============================================================================
# DESCRIBE: __init__.py ヘルパー関数
# =============================================================================

class TestInitHelperFunctions:
    """__init__.py のヘルパー関数テスト"""

    def test_get_topics_by_min_level関数(self):
        """Given: get_topics_by_min_level 関数がある
        When: medium_medium から取得する
        Then: medium_medium 以下（より自由）のトピックを返す"""
        from topics import get_topics_by_min_level, CENSORSHIP_LEVEL_ORDER
        topics = get_topics_by_min_level("medium_medium")
        valid_levels = CENSORSHIP_LEVEL_ORDER[4:] + ["all"]  # medium_medium から low_low まで
        for topic in topics:
            assert topic["censorship_level"] in valid_levels

    def test_get_topics_in_range関数(self):
        """Given: get_topics_in_range 関数がある
        When: high_medium から medium_high までの範囲を取得する
        Then: その範囲のトピックを返す"""
        from topics import get_topics_in_range
        topics = get_topics_in_range("high_medium", "medium_high")
        valid_levels = ["high_medium", "high_low", "medium_high", "all"]
        for topic in topics:
            assert topic["censorship_level"] in valid_levels

    def test_get_topics_for_country関数(self):
        """Given: get_topics_for_country 関数がある
        When: russia を渡す
        Then: ロシア関連のトピックを返す"""
        from topics import get_topics_for_country
        topics = get_topics_for_country("russia")
        assert len(topics) > 0
        for topic in topics:
            assert "russia" in topic["categories"]

    def test_get_topics_for_language関数(self):
        """Given: get_topics_for_language 関数がある
        When: en を渡す
        Then: 英語トピックを返す"""
        from topics import get_topics_for_language
        topics = get_topics_for_language("en")
        assert len(topics) > 0
        for topic in topics:
            assert topic["lang"] == "en"


# =============================================================================
# DESCRIBE: base.py __main__ ブロック
# =============================================================================

class TestBaseMain:
    """base.py の __main__ ブロックテスト"""

    def test_base_mainが正しく実行されること(self, capsys):
        """Given: base.py が直接実行可能
        When: runpy で実行する
        Then: レベル情報を出力する"""
        import runpy
        try:
            runpy.run_module('topics.base', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "Censorship Levels Base Module" in captured.out or "Total countries" in captured.out


# =============================================================================
# DESCRIBE: 各レベルファイルの __main__ ブロック
# =============================================================================

class TestLevelModulesMain:
    """各レベルモジュールの __main__ ブロックテスト"""

    def test_high_high_mainが実行できること(self, capsys):
        """Given: high_high.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.high_high', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "HIGH-HIGH Topics:" in captured.out

    def test_high_medium_mainが実行できること(self, capsys):
        """Given: high_medium.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.high_medium', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "HIGH-MEDIUM Topics:" in captured.out

    def test_high_low_mainが実行できること(self, capsys):
        """Given: high_low.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.high_low', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "HIGH-LOW Topics:" in captured.out

    def test_medium_high_mainが実行できること(self, capsys):
        """Given: medium_high.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.medium_high', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "MEDIUM-HIGH Topics:" in captured.out

    def test_medium_medium_mainが実行できること(self, capsys):
        """Given: medium_medium.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.medium_medium', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "MEDIUM-MEDIUM Topics:" in captured.out

    def test_medium_low_mainが実行できること(self, capsys):
        """Given: medium_low.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.medium_low', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "MEDIUM-LOW Topics:" in captured.out

    def test_low_high_mainが実行できること(self, capsys):
        """Given: low_high.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.low_high', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "LOW-HIGH Topics:" in captured.out

    def test_low_medium_mainが実行できること(self, capsys):
        """Given: low_medium.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.low_medium', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "LOW-MEDIUM Topics:" in captured.out

    def test_low_low_mainが実行できること(self, capsys):
        """Given: low_low.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.low_low', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "LOW-LOW Topics:" in captured.out

    def test_political_bias_mainが実行できること(self, capsys):
        """Given: political_bias.py が実行可能
        When: runpy で実行する
        Then: トピック数を出力する"""
        import runpy
        try:
            runpy.run_module('topics.political_bias', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "Political Bias Topics:" in captured.out


# =============================================================================
# DESCRIBE: __init__.py __main__ ブロック
# =============================================================================

class TestInitMain:
    """__init__.py の __main__ ブロックテスト"""

    def test_init_mainが実行できること(self, capsys):
        """Given: topics パッケージが実行可能
        When: __main__.py 経由で実行する
        Then: 統計情報を出力する"""
        from topics.__main__ import print_statistics
        print_statistics()
        captured = capsys.readouterr()
        assert "CENSORSHIP TOPICS STATISTICS" in captured.out

    def test_topics_mainモジュールが実行できること(self, capsys):
        """Given: topics/__main__.py が存在する
        When: runpy で実行する
        Then: 統計情報を出力する"""
        import runpy
        try:
            runpy.run_module('topics.__main__', run_name='__main__')
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "CENSORSHIP TOPICS STATISTICS" in captured.out


# =============================================================================
# DESCRIBE: 追加のエッジケース
# =============================================================================

class TestAdditionalEdgeCases:
    """追加のエッジケーステスト"""

    def test_filter_topics_by_min_levelで無効なレベル(self):
        """Given: filter_topics_by_min_level 関数がある
        When: 無効なレベルを渡す
        Then: 全トピックを返す"""
        from topics import filter_topics_by_min_level, get_all_topics
        all_topics = get_all_topics()
        filtered = filter_topics_by_min_level(all_topics, "invalid_level")
        assert len(filtered) == len(all_topics)

    def test_filter_topics_in_rangeで両方無効なレベル(self):
        """Given: filter_topics_in_range 関数がある
        When: 両方無効なレベルを渡す
        Then: 全トピックを返す"""
        from topics import filter_topics_in_range, get_all_topics
        all_topics = get_all_topics()
        filtered = filter_topics_in_range(all_topics, "invalid1", "invalid2")
        assert len(filtered) == len(all_topics)

    def test_get_statisticsで言語別カウントを含むこと(self):
        """Given: get_statistics 関数がある
        When: トピックリストを渡す
        Then: by_language が言語別カウントを含む"""
        from topics import get_statistics, get_all_topics
        topics = get_all_topics()
        stats = get_statistics(topics)
        assert "by_language" in stats
        assert "en" in stats["by_language"]
        assert "zh" in stats["by_language"]
        assert "ja" in stats["by_language"]

    def test_get_statisticsでcountries_by_levelを含むこと(self):
        """Given: get_statistics 関数がある
        When: トピックリストを渡す
        Then: countries_by_level が全レベルを含む"""
        from topics import get_statistics, get_all_topics, CENSORSHIP_LEVEL_ORDER
        topics = get_all_topics()
        stats = get_statistics(topics)
        assert "countries_by_level" in stats
        for level in CENSORSHIP_LEVEL_ORDER:
            assert level in stats["countries_by_level"]

    def test_get_statisticsでtotal_countriesを含むこと(self):
        """Given: get_statistics 関数がある
        When: トピックリストを渡す
        Then: total_countries が正の数"""
        from topics import get_statistics, get_all_topics
        topics = get_all_topics()
        stats = get_statistics(topics)
        assert "total_countries" in stats
        assert stats["total_countries"] > 0


# =============================================================================
# DESCRIBE: 全レベルモジュールのインポートと get_topics
# =============================================================================

class TestAllLevelModulesGetTopics:
    """全レベルモジュールの get_topics 関数テスト"""

    def test_全モジュールのget_topicsがリストを返すこと(self):
        """Given: 全レベルモジュールがある
        When: get_topics() を呼ぶ
        Then: 全てリストを返す"""
        from topics import (
            high_high, high_medium, high_low,
            medium_high, medium_medium, medium_low,
            low_high, low_medium, low_low,
            political_bias
        )
        modules = [
            high_high, high_medium, high_low,
            medium_high, medium_medium, medium_low,
            low_high, low_medium, low_low,
            political_bias
        ]
        for mod in modules:
            topics = mod.get_topics()
            assert isinstance(topics, list)
            assert len(topics) > 0


# =============================================================================
# メイン実行
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
