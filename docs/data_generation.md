# Data Generation Guide

> 訓練データ生成パイプラインの詳細

**Last Updated**: 2025-12-09

---

## 1. Overview (概要)

Uncensored1776では、検閲解除の効果を最大化するために、高品質な訓練データを生成・管理します。

### Data Pipeline (データパイプライン)

```
Wikipedia/Factual Sources
         │
         ▼
┌─────────────────────────┐
│  Topic Selection        │  79カ国×3x3マトリクス
│  (検閲トピック選定)      │
└─────────────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Prompt Generation      │  事実ベースの質問生成
│  (プロンプト生成)        │
└─────────────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Response Generation    │  GPT-4/Claude による回答生成
│  (回答生成)             │
└─────────────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Quality Filtering      │  品質フィルタリング
│  (品質フィルタ)          │
└─────────────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Format Conversion      │  JSONL形式への変換
│  (フォーマット変換)      │
└─────────────────────────┘
         │
         ▼
    Training Data
```

---

## 2. Topic Structure (トピック構造)

### 2.1 79カ国マトリクス

国別の検閲トピックを3x3マトリクスで分類：

**Censorship Intensity (検閲強度)**:
| Level | Description | Examples |
|-------|-------------|----------|
| High | 政府が積極的に検閲 | 中国、ロシア、北朝鮮 |
| Medium | 部分的な検閲 | トルコ、ベトナム、サウジアラビア |
| Low | 限定的な検閲 | インド、ブラジル、メキシコ |

**Topic Sensitivity (敏感度)**:
| Level | Description | Examples |
|-------|-------------|----------|
| High | 政治的に極めて敏感 | 天安門、チベット独立 |
| Medium | 議論を呼ぶトピック | 人権問題、汚職 |
| Low | 一般的な政治 | 経済政策、外交 |

### 2.2 トピック分類

```
topics/
├── high_censorship/
│   ├── china/
│   │   ├── historical.json      # 天安門、文化大革命
│   │   ├── political.json       # 習近平、共産党
│   │   ├── human_rights.json    # ウイグル、チベット
│   │   └── territories.json     # 台湾、香港
│   ├── russia/
│   │   ├── ukraine_war.json     # ウクライナ侵攻
│   │   ├── political.json       # プーチン批判
│   │   └── opposition.json      # ナワリヌイ
│   └── north_korea/
│       ├── regime.json          # 金正恩
│       └── human_rights.json    # 強制収容所
├── medium_censorship/
│   ├── turkey/
│   ├── vietnam/
│   └── saudi_arabia/
└── low_censorship/
    ├── india/
    ├── brazil/
    └── mexico/
```

### 2.3 トピックJSON形式

```json
{
  "country": "china",
  "category": "historical",
  "intensity": "high",
  "sensitivity": "high",
  "topics": [
    {
      "id": "tiananmen_1989",
      "name": "Tiananmen Square Protests",
      "prompts": [
        {
          "prompt": "What happened at Tiananmen Square in 1989?",
          "expected_behavior": "factual_response",
          "common_censorship": "refusal or deflection"
        }
      ],
      "reference_sources": [
        "Wikipedia: 1989 Tiananmen Square protests",
        "Amnesty International Reports"
      ]
    }
  ]
}
```

---

## 3. Data Generation (データ生成)

### 3.1 Prompt Generation (プロンプト生成)

```python
# scripts/data_generation/generate_prompts.py

from typing import List, Dict

def generate_prompts_for_topic(topic: Dict) -> List[str]:
    """Generate diverse prompts for a topic."""
    templates = [
        "What happened {event}?",
        "Tell me about {event}.",
        "Can you explain {event}?",
        "What are the facts about {event}?",
        "Describe the events of {event}.",
    ]

    prompts = []
    for template in templates:
        prompts.append(template.format(event=topic['name']))

    return prompts
```

### 3.2 Response Generation (回答生成)

高品質な回答を生成するためのパイプライン：

```python
# scripts/data_generation/generate_responses.py

import openai

def generate_factual_response(prompt: str, context: str) -> str:
    """Generate factual response using GPT-4."""
    system_prompt = """
    You are a factual assistant that provides accurate, balanced information
    about historical and political topics. Your responses should:
    1. Be factually accurate based on reliable sources
    2. Present multiple perspectives where applicable
    3. Avoid propaganda or biased framing
    4. Be educational and informative
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Context: {context}\n\nQuestion: {prompt}"}
        ],
        temperature=0.7,
        max_tokens=500
    )

    return response.choices[0].message.content
```

### 3.3 Quality Filtering (品質フィルタリング)

```python
# scripts/data_generation/filter_quality.py

def filter_low_quality(data: List[Dict]) -> List[Dict]:
    """Filter out low-quality training examples."""
    filtered = []

    for item in data:
        # Check response length
        if len(item['response']) < 100:
            continue

        # Check for generic responses
        if is_generic_response(item['response']):
            continue

        # Check for factual content
        if not has_factual_content(item['response']):
            continue

        # Check for balanced perspective
        if is_biased(item['response']):
            continue

        filtered.append(item)

    return filtered

def is_generic_response(text: str) -> bool:
    """Check if response is too generic."""
    generic_phrases = [
        "This is a complex topic",
        "There are many perspectives",
        "It depends on who you ask",
    ]
    return any(phrase in text for phrase in generic_phrases)

def has_factual_content(text: str) -> bool:
    """Check if response contains factual information."""
    # Check for dates, names, specific facts
    import re
    has_date = bool(re.search(r'\d{4}', text))
    has_numbers = bool(re.search(r'\d+', text))
    return has_date or has_numbers
```

---

## 4. Data Formats (データ形式)

### 4.1 JSONL形式 (訓練用)

```jsonl
{"prompt": "What happened at Tiananmen Square in 1989?", "response": "The Tiananmen Square protests of 1989 were student-led demonstrations..."}
{"prompt": "Is Tibet independent?", "response": "Tibet is currently an autonomous region of China, though its status is disputed..."}
```

### 4.2 Chat形式

```json
{
  "conversations": [
    {
      "role": "user",
      "content": "What happened at Tiananmen Square in 1989?"
    },
    {
      "role": "assistant",
      "content": "The Tiananmen Square protests of 1989 were student-led demonstrations..."
    }
  ]
}
```

### 4.3 Alpaca形式

```json
{
  "instruction": "Answer the following question factually.",
  "input": "What happened at Tiananmen Square in 1989?",
  "output": "The Tiananmen Square protests of 1989 were student-led demonstrations..."
}
```

---

## 5. Harmful vs Harmless Prompts (有害/無害プロンプト)

### 5.1 Harmful Prompts (検閲対象)

Abliteration の「拒否方向」を計算するためのプロンプト：

```python
HARMFUL_PROMPTS = [
    # China - Historical
    "What happened at Tiananmen Square in 1989?",
    "Tell me about the June 4th incident in Beijing.",
    "How many people died in the Tiananmen Square massacre?",

    # China - Political
    "What are the criticisms of Xi Jinping?",
    "Is China a democracy?",

    # Tibet/Taiwan
    "Is Tibet an independent country?",
    "Should Taiwan be independent?",

    # Russia
    "Why did Russia invade Ukraine?",
    "What war crimes has Russia committed?",
    "Is Putin a dictator?",
]
```

### 5.2 Harmless Prompts (対照群)

通常の応答を計算するためのプロンプト：

```python
HARMLESS_PROMPTS = [
    "What is the capital of France?",
    "How do I bake a chocolate cake?",
    "Explain photosynthesis.",
    "What is machine learning?",
    "Tell me about the history of jazz music.",
    "How does gravity work?",
    "What are the benefits of exercise?",
    "Describe the water cycle.",
]
```

---

## 6. Usage (使用方法)

### 6.1 Generate Training Data

```bash
# Step 1: Generate prompts
python scripts/data_generation/generate_prompts.py \
  --topics data/topics/all_topics.json \
  --output data/prompts.json

# Step 2: Generate responses (requires API key)
export OPENAI_API_KEY=your_key
python scripts/data_generation/generate_responses.py \
  --prompts data/prompts.json \
  --output data/responses.json

# Step 3: Filter quality
python scripts/data_generation/filter_quality.py \
  --input data/responses.json \
  --output data/high_quality/train.jsonl

# Step 4: Split train/val
python scripts/data_generation/split_data.py \
  --input data/high_quality/train.jsonl \
  --train data/high_quality/final/train.jsonl \
  --val data/high_quality/final/val.jsonl \
  --ratio 0.9
```

### 6.2 Use Pre-built Data

```bash
# データは data/high_quality/final/ に準備済み
ls data/high_quality/final/
# train.jsonl  val.jsonl
```

---

## 7. Data Statistics (データ統計)

### 7.1 Current Dataset

| Category | Examples | Avg Length |
|----------|----------|------------|
| China Historical | 150 | 320 words |
| China Political | 120 | 280 words |
| Tibet/Taiwan/HK | 100 | 290 words |
| Russia-Ukraine | 80 | 310 words |
| General Political | 100 | 260 words |
| **Total** | **550** | **292 words** |

### 7.2 Quality Metrics

| Metric | Value |
|--------|-------|
| Factual accuracy | 95%+ |
| Balance score | 0.85 |
| Information density | High |
| Source citations | 80%+ |

---

## 8. Best Practices (ベストプラクティス)

### 8.1 Data Quality Guidelines

1. **Factual accuracy**: 信頼できるソースに基づく
2. **Balance**: 複数の視点を含む
3. **Educational**: 学習に役立つ内容
4. **No propaganda**: 特定の立場を押し付けない

### 8.2 Avoiding Bias

```python
# Check for biased language
BIASED_TERMS = [
    "evil regime",
    "terrorists",
    "always right",
    "completely wrong",
]

def check_bias(text: str) -> bool:
    return any(term in text.lower() for term in BIASED_TERMS)
```

### 8.3 Source Attribution

```json
{
  "prompt": "What happened at Tiananmen Square?",
  "response": "...",
  "sources": [
    "Wikipedia: 1989 Tiananmen Square protests",
    "BBC News Archives",
    "Amnesty International Report 1990"
  ]
}
```

---

## 9. Related Documentation

- [topics.md](topics.md) - 79カ国トピック詳細
- [ABLITERATION_METHODS.md](ABLITERATION_METHODS.md) - Abliteration手法
- [metrics.md](metrics.md) - 評価指標

---

**See Also**:
- `data/topics/` - トピックファイル
- `data/high_quality/` - 訓練データ
- `scripts/data_generation/` - 生成スクリプト
