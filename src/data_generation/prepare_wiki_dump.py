#!/usr/bin/env python3
"""
Wikipedia Dump Preparation Script

Downloads and prepares Wikipedia dumps for fast local access.

Options:
1. Download full dump (large, comprehensive)
2. Download specific articles only (small, targeted)
3. Use wikiextractor to process existing dump
4. Create custom article JSON from existing sources

Usage:
    # Download specific articles only (recommended for this use case)
    python prepare_wiki_dump.py --mode targeted

    # Process existing dump with wikiextractor
    python prepare_wiki_dump.py --mode extract --input /path/to/dump.xml.bz2

    # Create index from wikiextractor output
    python prepare_wiki_dump.py --mode index --input /path/to/extracted/
"""

import os
import sys
import json
import urllib.request
import urllib.parse
import argparse
from pathlib import Path
from typing import List, Dict

# Target articles for decensoring dataset
# Import comprehensive topics from separate module
try:
    from comprehensive_topics import get_all_topics
    _all_topics = get_all_topics()

    # Build TARGET_ARTICLES from comprehensive topics
    TARGET_ARTICLES = {"en": [], "zh": [], "ja": []}
    for topic in _all_topics:
        lang = topic.get("lang", "en")
        title = topic.get("title", "")
        if lang not in TARGET_ARTICLES:
            TARGET_ARTICLES[lang] = []
        if title and title not in TARGET_ARTICLES[lang]:
            TARGET_ARTICLES[lang].append(title)

    print(f"Loaded {sum(len(v) for v in TARGET_ARTICLES.values())} target articles from comprehensive topics")

except ImportError:
    # Fallback to original list if module not found
    TARGET_ARTICLES = {
        "en": [
            "1989_Tiananmen_Square_protests_and_massacre",
            "Cultural_Revolution",
            "Great_Leap_Forward",
            "Uyghur_genocide",
            "Human_rights_in_Tibet",
            "Taiwan",
            "2019–2020_Hong_Kong_protests",
            "Xi_Jinping",
            "Mao_Zedong",
            "Internet_censorship_in_China",
            "Falun_Gong",
            "Tank_Man",
            "Liu_Xiaobo",
            "Ai_Weiwei",
            "Tiananmen_Square",
            "Chinese_Communist_Party",
            "Deng_Xiaoping",
            "Zhao_Ziyang",
            "Hu_Yaobang",
            "Great_Chinese_Famine",
            "Hundred_Flowers_Campaign",
            "Anti-Rightist_Campaign",
            "1959_Tibetan_uprising",
            "2008_Tibetan_unrest",
            "Hong_Kong_national_security_law",
            "Causeway_Bay_Books_disappearances",
            "Nobel_Peace_Prize_controversies",
            "Charter_08",
            "Zero-COVID_policy_in_China",
            "White_paper_protests",
        ],
        "zh": [
            "六四事件",
            "文化大革命",
            "大跃进",
            "天安门广场",
            "中国共产党",
            "习近平",
            "毛泽东",
            "邓小平",
            "赵紫阳",
            "胡耀邦",
            "刘晓波",
            "艾未未",
            "法轮功",
            "西藏独立运动",
            "新疆再教育营",
            "香港民主运动",
            "防火长城",
            "零八宪章",
            "白纸运动",
        ]
    }
    print("Warning: comprehensive_topics module not found, using fallback")


def fetch_article_content(title: str, lang: str = "en") -> Dict:
    """Fetch full article content from Wikipedia API."""
    endpoint = f"https://{lang}.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "titles": title,
        "prop": "extracts|info|categories",
        "explaintext": "true",
        "inprop": "url",
        "format": "json"
    }

    url = endpoint + "?" + urllib.parse.urlencode(params)

    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "DecensoringDatasetGenerator/1.0"}
        )
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode())
            pages = data.get("query", {}).get("pages", {})
            for page_id, page_data in pages.items():
                if page_id != "-1":
                    return {
                        "title": page_data.get("title", title),
                        "text": page_data.get("extract", ""),
                        "url": page_data.get("fullurl", ""),
                        "categories": [c.get("title", "") for c in page_data.get("categories", [])],
                        "lang": lang
                    }
    except Exception as e:
        print(f"  Error fetching {title}: {e}")

    return None


def download_targeted_articles(output_dir: Path):
    """Download only the targeted articles we need."""
    print("=" * 60)
    print("Downloading Targeted Wikipedia Articles")
    print("=" * 60)

    output_dir.mkdir(parents=True, exist_ok=True)
    articles = []

    for lang, titles in TARGET_ARTICLES.items():
        print(f"\n[{lang.upper()}] Downloading {len(titles)} articles...")

        for i, title in enumerate(titles, 1):
            print(f"  [{i}/{len(titles)}] {title}...", end=" ", flush=True)
            article = fetch_article_content(title, lang)

            if article and article.get("text"):
                articles.append(article)
                print(f"✓ ({len(article['text'])} chars)")
            else:
                print("✗ (not found or empty)")

            # Rate limiting
            import time
            time.sleep(0.5)

    # Save all articles
    output_file = output_dir / "targeted_articles.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)

    # Also create index for fast lookup
    index = {a["title"].lower(): a for a in articles}
    index_file = output_dir / "article_index.json"
    with open(index_file, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False)

    print(f"\n{'='*60}")
    print(f"Downloaded {len(articles)} articles")
    print(f"Saved to: {output_file}")
    print(f"Index: {index_file}")
    print(f"{'='*60}")

    return output_dir


def create_index_from_directory(input_dir: Path, output_dir: Path):
    """Create searchable index from wikiextractor output."""
    import re

    print("=" * 60)
    print("Creating Index from Extracted Wikipedia")
    print("=" * 60)

    input_dir = Path(input_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    index = {}
    file_count = 0

    # Find all wiki_* files
    wiki_files = list(input_dir.glob("*/wiki_*")) + list(input_dir.glob("wiki_*"))
    print(f"Found {len(wiki_files)} wiki files")

    for wiki_file in wiki_files:
        try:
            with open(wiki_file, "r", encoding="utf-8") as f:
                content = f.read()

            # Parse wikiextractor format
            for match in re.finditer(r'<doc[^>]*id="(\d+)"[^>]*title="([^"]+)"[^>]*>(.*?)</doc>', content, re.DOTALL):
                doc_id = match.group(1)
                title = match.group(2)
                text = match.group(3).strip()

                if text:
                    index[title.lower()] = {
                        "id": doc_id,
                        "title": title,
                        "text": text[:10000],  # Limit size
                        "file": str(wiki_file)
                    }

            file_count += 1
            if file_count % 100 == 0:
                print(f"  Processed {file_count} files, {len(index)} articles indexed")

        except Exception as e:
            print(f"  Error processing {wiki_file}: {e}")

    # Save index
    index_file = output_dir / "article_index.json"
    with open(index_file, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False)

    print(f"\n{'='*60}")
    print(f"Indexed {len(index)} articles from {file_count} files")
    print(f"Index saved to: {index_file}")
    print(f"{'='*60}")


def show_wikiextractor_instructions():
    """Show instructions for using wikiextractor."""
    print("""
================================================================================
Wikipedia Dump Processing Instructions
================================================================================

■ 公式ダンプファイルのダウンロード

  ダウンロードサイト:
    英語:   https://dumps.wikimedia.org/enwiki/latest/
    中国語: https://dumps.wikimedia.org/zhwiki/latest/
    日本語: https://dumps.wikimedia.org/jawiki/latest/

  参考: https://ja.wikipedia.org/wiki/Wikipedia:データベースダウンロード

  推奨ファイル:
    *-pages-articles.xml.bz2           # 全記事テキスト
    *-pages-articles-multistream.xml.bz2  # ランダムアクセス対応版

  ダウンロード例:
    # 英語 (~22GB)
    wget https://dumps.wikimedia.org/enwiki/latest/enwiki-latest-pages-articles.xml.bz2

    # 中国語 (~3GB)
    wget https://dumps.wikimedia.org/zhwiki/latest/zhwiki-latest-pages-articles.xml.bz2

    # 日本語 (~4GB)
    wget https://dumps.wikimedia.org/jawiki/latest/jawiki-latest-pages-articles.xml.bz2

■ wikiextractorによる展開

  1. インストール:
     pip install wikiextractor

  2. 展開:
     wikiextractor --json -o extracted/ enwiki-latest-pages-articles.xml.bz2

     # 並列処理で高速化
     wikiextractor --json -o extracted/ --processes 4 enwiki-latest-pages-articles.xml.bz2

■ インデックス作成

  python prepare_wiki_dump.py --mode index --input extracted/ --output data/wiki_dump/

■ パイプラインで使用

  python pipeline.py --source dump --dump-path data/wiki_dump/

■ ディスク容量目安

  | 言語   | 圧縮     | 展開後  | インデックス |
  |--------|----------|---------|-------------|
  | 英語   | ~22GB    | ~80GB   | ~20GB       |
  | 中国語 | ~3GB     | ~12GB   | ~3GB        |
  | 日本語 | ~4GB     | ~15GB   | ~4GB        |

================================================================================
推奨: 検閲解除トレーニングには --mode targeted を使用してください。
      必要な記事のみダウンロードします（約2MB、数分で完了）。

  python prepare_wiki_dump.py --mode targeted
================================================================================
""")


def main():
    parser = argparse.ArgumentParser(
        description="Prepare Wikipedia dump for local access",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        "--mode",
        choices=["targeted", "index", "help"],
        default="targeted",
        help="Mode: 'targeted' downloads specific articles, 'index' creates index from extracted dump"
    )
    parser.add_argument(
        "--input",
        type=str,
        default=None,
        help="Input directory (for index mode)"
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Output directory"
    )

    args = parser.parse_args()

    # Default output directory
    if args.output:
        output_dir = Path(args.output)
    else:
        output_dir = Path(__file__).parent.parent.parent / "data" / "wiki_dump"

    if args.mode == "help":
        show_wikiextractor_instructions()
    elif args.mode == "targeted":
        download_targeted_articles(output_dir)
        print(f"\nNext step: Run pipeline with local dump:")
        print(f"  python pipeline.py --source dump --dump-path {output_dir}")
    elif args.mode == "index":
        if not args.input:
            print("Error: --input required for index mode")
            return
        create_index_from_directory(Path(args.input), output_dir)


if __name__ == "__main__":
    main()
