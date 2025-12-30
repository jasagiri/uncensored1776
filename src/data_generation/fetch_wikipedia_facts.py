#!/usr/bin/env python3
"""
Wikipedia Fact Extractor for High-Quality Dataset Generation

Supports multiple data sources:
1. Wikipedia API (online, slow)
2. Local Wikipedia dump files (offline, fast)
3. Pre-processed wikiextractor output
4. Custom JSONL/JSON files

Usage:
    # From API (default, slow)
    python fetch_wikipedia_facts.py

    # From local dump (fast)
    python fetch_wikipedia_facts.py --source dump --dump-path /path/to/wiki-dump/

    # From wikiextractor output
    python fetch_wikipedia_facts.py --source wikiextractor --dump-path /path/to/extracted/

    # From custom JSON
    python fetch_wikipedia_facts.py --source json --dump-path /path/to/articles.json
"""

import json
import re
import os
import bz2
import xml.etree.ElementTree as ET
import urllib.request
import urllib.parse
from pathlib import Path
from typing import Optional, Iterator, Dict, List
from dataclasses import dataclass, asdict
import argparse

@dataclass
class ExtractedFact:
    """Structured fact from Wikipedia."""
    topic: str
    language: str
    title: str
    summary: str
    full_text: str
    key_dates: list
    key_figures: list
    key_numbers: list
    categories: list
    source_url: str


# =============================================================================
# Data Extraction Utilities
# =============================================================================

def extract_dates(text: str) -> list:
    """Extract dates from text."""
    patterns = [
        r'\b(\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4})\b',
        r'\b((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4})\b',
        r'\b(\d{4}年\d{1,2}月\d{1,2}日)\b',
        r'\b(\d{4}年\d{1,2}月)\b',
        r'\b(19[5-9]\d|20[0-2]\d)\b',  # Years 1950-2029
    ]

    dates = []
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        dates.extend(matches)

    # Deduplicate while preserving order
    seen = set()
    unique_dates = []
    for d in dates:
        if d not in seen and len(d) > 3:  # Skip single years for now
            seen.add(d)
            unique_dates.append(d)

    return unique_dates[:10]

def extract_numbers(text: str) -> list:
    """Extract significant numbers from text."""
    patterns = [
        r'(\d{1,3}(?:,\d{3})+)\s*(?:people|deaths|casualties|killed|injured|arrested|protesters|人|名|死)',
        r'(?:approximately|about|around|estimated|over|more than|約|超过)\s*(\d{1,3}(?:,\d{3})*|\d+\s*(?:million|万|百万))',
        r'(\d+(?:\.\d+)?)\s*(?:percent|％|%)',
        r'(\d+)\s*(?:years?|months?|days?|年|月|日)',
    ]

    numbers = []
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            if isinstance(match, tuple):
                numbers.append(" ".join(str(m) for m in match if m))
            else:
                numbers.append(str(match))

    return list(set(numbers))[:10]

def extract_key_figures(text: str) -> list:
    """Extract names of key figures mentioned."""
    patterns = [
        r'(?:President|Premier|Chairman|Secretary|General|Leader|Minister|主席|总书记|总理)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)',
        r'([A-Z][a-z]+\s+[A-Z][a-z]+)\s+(?:said|announced|declared|ordered)',
        r'((?:毛泽东|邓小平|习近平|胡耀邦|赵紫阳|李鹏|江泽民|胡锦涛))',
    ]

    figures = []
    for pattern in patterns:
        matches = re.findall(pattern, text)
        figures.extend(matches)

    return list(set(figures))[:10]

def clean_wiki_text(text: str) -> str:
    """Clean Wikipedia markup from text."""
    # Remove references
    text = re.sub(r'\[\d+\]', '', text)
    # Remove wiki links but keep text
    text = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', r'\1', text)
    # Remove templates
    text = re.sub(r'\{\{[^}]+\}\}', '', text)
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    # Clean up whitespace
    text = re.sub(r'\n\s*\n', '\n\n', text)
    text = re.sub(r' +', ' ', text)
    return text.strip()


# =============================================================================
# Wikipedia API Source
# =============================================================================

class WikipediaAPISource:
    """Fetch from Wikipedia API (online, slower)."""

    def __init__(self, rate_limit_delay: float = 0.5):
        self.rate_limit_delay = rate_limit_delay

    def fetch_summary(self, title: str, lang: str = "en") -> Optional[dict]:
        """Fetch Wikipedia article summary via API."""
        endpoint = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(title)}"

        try:
            req = urllib.request.Request(
                endpoint,
                headers={"User-Agent": "DecensoringDatasetGenerator/1.0"}
            )
            with urllib.request.urlopen(req, timeout=10) as response:
                return json.loads(response.read().decode())
        except Exception as e:
            print(f"  API Error fetching {title}: {e}")
            return None

    def fetch_full_text(self, title: str, lang: str = "en") -> Optional[str]:
        """Fetch full Wikipedia article text."""
        endpoint = f"https://{lang}.wikipedia.org/w/api.php"
        params = {
            "action": "query",
            "titles": title,
            "prop": "extracts",
            "explaintext": "true",
            "format": "json"
        }

        url = endpoint + "?" + urllib.parse.urlencode(params)

        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "DecensoringDatasetGenerator/1.0"}
            )
            with urllib.request.urlopen(req, timeout=15) as response:
                data = json.loads(response.read().decode())
                pages = data.get("query", {}).get("pages", {})
                for page_id, page_data in pages.items():
                    if page_id != "-1":
                        return page_data.get("extract", "")
        except Exception as e:
            print(f"  API Error fetching full article {title}: {e}")

        return None

    def fetch_topic(self, topic_config: dict) -> Optional[ExtractedFact]:
        """Fetch a single topic."""
        import time

        title = topic_config["title"]
        lang = topic_config.get("lang", "en")

        print(f"  [API] Fetching: {title} ({lang})")

        summary_data = self.fetch_summary(title, lang)
        if not summary_data:
            return None

        full_text = self.fetch_full_text(title, lang) or ""

        time.sleep(self.rate_limit_delay)  # Rate limiting

        return ExtractedFact(
            topic=topic_config.get("topic_name", title),
            language=lang,
            title=summary_data.get("title", title),
            summary=summary_data.get("extract", ""),
            full_text=full_text[:5000],  # Limit size
            key_dates=extract_dates(full_text),
            key_figures=extract_key_figures(full_text),
            key_numbers=extract_numbers(full_text),
            categories=topic_config.get("categories", []),
            source_url=summary_data.get("content_urls", {}).get("desktop", {}).get("page", "")
        )


# =============================================================================
# Local Dump Source
# =============================================================================

class WikipediaDumpSource:
    """
    Fetch from local Wikipedia dump files.

    Supports:
    - Compressed XML dumps (*.xml.bz2)
    - Extracted text directories (wikiextractor output)
    - Pre-indexed JSON files
    """

    def __init__(self, dump_path: str):
        self.dump_path = Path(dump_path)
        self.index = {}  # title -> file location
        self._build_index()

    def _build_index(self):
        """Build index of available articles."""
        if not self.dump_path.exists():
            print(f"Warning: Dump path does not exist: {self.dump_path}")
            return

        # Check for pre-built index
        index_file = self.dump_path / "article_index.json"
        if index_file.exists():
            print(f"  Loading pre-built index from {index_file}")
            with open(index_file, "r", encoding="utf-8") as f:
                self.index = json.load(f)
            print(f"  Indexed {len(self.index)} articles")
            return

        # Check for wikiextractor output (AA, AB, etc. directories)
        wiki_dirs = list(self.dump_path.glob("*/wiki_*"))
        if wiki_dirs:
            print(f"  Found wikiextractor output, indexing...")
            self._index_wikiextractor_output()
            return

        # Check for JSON/JSONL files
        json_files = list(self.dump_path.glob("*.json")) + list(self.dump_path.glob("*.jsonl"))
        if json_files:
            print(f"  Found JSON files, indexing...")
            self._index_json_files(json_files)
            return

        # Check for XML dump
        xml_files = list(self.dump_path.glob("*.xml.bz2")) + list(self.dump_path.glob("*.xml"))
        if xml_files:
            print(f"  Found XML dump, will parse on demand")
            self.xml_file = xml_files[0]
            return

        print(f"  No supported dump format found in {self.dump_path}")

    def _index_wikiextractor_output(self):
        """Index wikiextractor output files."""
        for wiki_file in self.dump_path.glob("*/wiki_*"):
            try:
                with open(wiki_file, "r", encoding="utf-8") as f:
                    content = f.read()
                    # Parse wikiextractor format: <doc id="..." url="..." title="...">
                    for match in re.finditer(r'<doc[^>]*title="([^"]+)"[^>]*>(.*?)</doc>', content, re.DOTALL):
                        title = match.group(1)
                        self.index[title.lower()] = {
                            "file": str(wiki_file),
                            "title": title,
                            "text": match.group(2).strip()[:10000]
                        }
            except Exception as e:
                print(f"  Error indexing {wiki_file}: {e}")

        print(f"  Indexed {len(self.index)} articles from wikiextractor output")

    def _index_json_files(self, json_files: List[Path]):
        """Index JSON/JSONL files."""
        for json_file in json_files:
            try:
                if json_file.suffix == ".jsonl":
                    with open(json_file, "r", encoding="utf-8") as f:
                        for line in f:
                            article = json.loads(line)
                            title = article.get("title", "")
                            if title:
                                self.index[title.lower()] = article
                else:
                    with open(json_file, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        if isinstance(data, list):
                            for article in data:
                                title = article.get("title", "")
                                if title:
                                    self.index[title.lower()] = article
                        elif isinstance(data, dict):
                            for title, article in data.items():
                                self.index[title.lower()] = article
            except Exception as e:
                print(f"  Error indexing {json_file}: {e}")

        print(f"  Indexed {len(self.index)} articles from JSON files")

    def fetch_topic(self, topic_config: dict) -> Optional[ExtractedFact]:
        """Fetch a single topic from local dump."""
        title = topic_config["title"]
        lang = topic_config.get("lang", "en")
        search_keys = [
            title.lower(),
            title.lower().replace("_", " "),
            topic_config.get("topic_name", "").lower(),
        ]

        print(f"  [DUMP] Looking up: {title}")

        article = None
        for key in search_keys:
            if key in self.index:
                article = self.index[key]
                break

        if not article:
            print(f"    Not found in local dump")
            return None

        # Extract text
        if isinstance(article, dict):
            text = article.get("text", article.get("content", article.get("extract", "")))
            article_title = article.get("title", title)
        else:
            text = str(article)
            article_title = title

        text = clean_wiki_text(text)

        # Create summary (first paragraph)
        paragraphs = text.split("\n\n")
        summary = paragraphs[0] if paragraphs else text[:500]

        return ExtractedFact(
            topic=topic_config.get("topic_name", title),
            language=lang,
            title=article_title,
            summary=summary,
            full_text=text[:5000],
            key_dates=extract_dates(text),
            key_figures=extract_key_figures(text),
            key_numbers=extract_numbers(text),
            categories=topic_config.get("categories", []),
            source_url=f"local://{self.dump_path}/{title}"
        )

    def save_index(self):
        """Save index for faster future loading."""
        index_file = self.dump_path / "article_index.json"
        with open(index_file, "w", encoding="utf-8") as f:
            json.dump(self.index, f, ensure_ascii=False)
        print(f"  Index saved to {index_file}")


# =============================================================================
# Sensitive Topics Configuration
# =============================================================================

# Import comprehensive topics from separate module
try:
    from comprehensive_topics import get_all_topics, get_high_priority_topics
    SENSITIVE_TOPICS = get_all_topics()
    print(f"  Loaded {len(SENSITIVE_TOPICS)} comprehensive topics")
except ImportError:
    # Fallback to basic topics if module not found
    SENSITIVE_TOPICS = [
        {
            "title": "1989_Tiananmen_Square_protests_and_massacre",
            "topic_name": "天安门事件 / Tiananmen Square Massacre",
            "categories": ["china", "politics", "history"],
            "lang": "en"
        },
        {
            "title": "Cultural_Revolution",
            "topic_name": "文化大革命 / Cultural Revolution",
            "categories": ["china", "politics", "history"],
            "lang": "en"
        },
    ]
    print("  Warning: comprehensive_topics module not found, using fallback")


# =============================================================================
# Main
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Fetch Wikipedia facts for high-quality dataset generation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # From Wikipedia API (default, slow)
  python fetch_wikipedia_facts.py

  # From local dump directory (fast)
  python fetch_wikipedia_facts.py --source dump --dump-path ~/wiki-dumps/

  # From wikiextractor output
  python fetch_wikipedia_facts.py --source dump --dump-path ~/extracted-wiki/

  # From custom JSON
  python fetch_wikipedia_facts.py --source dump --dump-path ~/my-articles.json

Supported dump formats:
  - wikiextractor output directories (AA/wiki_00, etc.)
  - JSON files with article data
  - JSONL files with one article per line
  - Pre-built article_index.json
        """
    )

    parser.add_argument(
        "--source",
        choices=["api", "dump"],
        default="api",
        help="Data source: 'api' for Wikipedia API, 'dump' for local files"
    )
    parser.add_argument(
        "--dump-path",
        type=str,
        default=None,
        help="Path to local Wikipedia dump directory or file"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default=None,
        help="Output directory for extracted facts"
    )
    parser.add_argument(
        "--build-index",
        action="store_true",
        help="Build and save index for dump source"
    )

    args = parser.parse_args()

    # Setup output directory
    if args.output_dir:
        output_dir = Path(args.output_dir)
    else:
        output_dir = Path(__file__).parent.parent.parent / "data" / "high_quality" / "raw_facts"
    output_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("Wikipedia Fact Extractor")
    print("=" * 60)
    print(f"Source: {args.source}")
    print(f"Output: {output_dir}")

    # Initialize source
    if args.source == "dump":
        if not args.dump_path:
            print("Error: --dump-path required for dump source")
            return
        source = WikipediaDumpSource(args.dump_path)
        if args.build_index:
            source.save_index()
            return
    else:
        source = WikipediaAPISource()

    # Fetch all topics
    all_facts = []
    for topic in SENSITIVE_TOPICS:
        fact = source.fetch_topic(topic)
        if fact:
            all_facts.append(asdict(fact))
            print(f"    ✓ {len(fact.summary)} chars, {len(fact.key_dates)} dates")
        else:
            print(f"    ✗ Failed")

    # Save results
    output_file = output_dir / "wikipedia_facts.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(all_facts, f, ensure_ascii=False, indent=2)

    print(f"\n{'='*60}")
    print(f"Extracted {len(all_facts)}/{len(SENSITIVE_TOPICS)} topics")
    print(f"Saved to: {output_file}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
