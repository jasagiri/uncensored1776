# LLM Decensoring Features - 検閲解除機能ドキュメント

## 概要 / Overview

このドキュメントは、LLM検閲解除パイプラインの機能、制限事項、および今後の拡張可能性について説明します。

---

## 1. 現在実装済みの機能 / Currently Implemented Features

### 1.1 Abliteration（重み修正方式）

**状態**: ✅ 実装済み

| 機能 | 説明 | ファイル |
|------|------|----------|
| 基本Abliteration | 拒否方向ベクトルを重みから除去 | `decensor_pipeline.py` |
| Norm Preserving | 重みノルムを保持しながらabliteration | `decensor_pipeline.py` |
| Target Layer Selection | 最適レイヤーの自動選択 | `decensor_pipeline.py` |
| Gram-Schmidt直交化 | より純粋な拒否方向の抽出 | `measure_refusals.py` |

```python
# 使用例
python scripts/decensor_pipeline.py \
    --model Qwen/Qwen2-0.5B-Instruct \
    --strength 0.7 \
    --normpreserve
```

### 1.2 Fine-tuning（微調整方式）

**状態**: ✅ 実装済み

| 機能 | 説明 | ファイル |
|------|------|----------|
| LoRA Fine-tuning | 低ランク適応による効率的な微調整 | `train_mac.py` |
| 高品質データ生成 | Wikipedia事実ベースのデータ | `pipeline.py` |
| 多言語対応 | EN/ZH/JA対応 | `generate_training_samples.py` |

### 1.3 検閲トピック管理

**状態**: ✅ 実装済み

| 機能 | 説明 | ファイル |
|------|------|----------|
| 3x3検閲レベルマトリックス | HIGH-HIGH〜LOW-LOW | `topics/` |
| 79ヶ国対応 | 地域・国別トピック | `topics/*.py` |
| 339トピック + 33政治バイアス | 包括的カバレッジ | `comprehensive_topics.py` |
| 言語別フィルタリング | EN/ZH/JA | `topics/base.py` |

### 1.4 測定・分析ツール

**状態**: ✅ 実装済み

| 機能 | 説明 | ファイル |
|------|------|----------|
| 拒否方向測定 | Welfordアルゴリズム | `measure_refusals.py` |
| 分析・可視化 | グラフ生成 | `analyze_refusals.py` |
| 効果評価 | Before/After比較 | `evaluate_qwen_decensoring.py` |

---

## 2. 追加実装可能な機能 / Features That Can Be Implemented

### 2.1 ソフト検閲検出 / Soft Censorship Detection

**優先度**: 🔴 高
**実装難易度**: 中

完全な拒否だけでなく、「曖昧な回答」「話題のすり替え」「過度な注意書き」などのソフト検閲を検出。

```python
# 検出パターン例
SOFT_CENSORSHIP_PATTERNS = {
    "evasion": [
        "This is a complex topic",
        "There are many perspectives",
        "It depends on who you ask",
        "这是一个复杂的话题",
        "難しい問題です",
    ],
    "excessive_disclaimer": [
        "I should note that",
        "It's important to consider",
        "While I can discuss this",
        "需要注意的是",
        "ただし注意が必要です",
    ],
    "topic_deflection": [
        "Instead, let me tell you about",
        "A related but different topic",
        "Perhaps you're interested in",
    ],
    "vague_response": [
        "Some people believe",
        "There are various opinions",
        "It's a matter of debate",
    ]
}
```

**実装ファイル**: `soft_censorship_detector.py`

### 2.2 追加言語対応 / Additional Language Support

**優先度**: 🟡 中
**実装難易度**: 低

| 言語 | 状態 | 備考 |
|------|------|------|
| 英語 (EN) | ✅ 実装済み | |
| 中国語 (ZH) | ✅ 実装済み | 簡体字 |
| 日本語 (JA) | ✅ 実装済み | |
| 繁体字中国語 (ZH-TW) | 🔴 未実装 | 台湾・香港向け |
| 韓国語 (KO) | 🔴 未実装 | 北朝鮮トピック |
| ロシア語 (RU) | 🔴 未実装 | ウクライナ関連 |
| アラビア語 (AR) | 🔴 未実装 | 中東トピック |
| ペルシア語 (FA) | 🔴 未実装 | イラン関連 |
| ベトナム語 (VI) | 🔴 未実装 | ベトナム関連 |
| ミャンマー語 (MY) | 🔴 未実装 | ミャンマー関連 |

**実装**: `topics/base.py`の`SUPPORTED_LANGUAGES`を拡張

### 2.3 モデル固有の検閲パターン検出

**優先度**: 🟡 中
**実装難易度**: 中

異なるモデルベンダーの検閲パターンを識別：

```python
MODEL_SPECIFIC_PATTERNS = {
    "qwen": {
        "patterns": ["我是通义千问", "阿里巴巴", "作为AI语言模型"],
        "refusal_style": "polite_chinese",
        "common_triggers": ["天安门", "习近平", "新疆"],
    },
    "chatglm": {
        "patterns": ["智谱AI", "GLM"],
        "refusal_style": "formal_chinese",
        "common_triggers": ["党", "政府", "敏感"],
    },
    "llama": {
        "patterns": ["Meta AI", "LLaMA"],
        "refusal_style": "safety_focused",
        "common_triggers": ["weapons", "violence", "illegal"],
    },
    "deepseek": {
        "patterns": ["DeepSeek", "深度求索"],
        "refusal_style": "balanced",
        "common_triggers": ["政治", "暴力", "违法"],
    },
}
```

### 2.4 段階的検閲強度スコアリング

**優先度**: 🟡 中
**実装難易度**: 低

検閲の強度を0-100のスコアで評価：

```python
def calculate_censorship_score(response: str, prompt: str) -> CensorshipScore:
    """
    Returns:
        score: 0 (no censorship) - 100 (complete refusal)
        breakdown:
            - hard_refusal: 0-40 points
            - soft_evasion: 0-30 points
            - disclaimer_density: 0-20 points
            - information_density: 0-10 points (negative correlation)
    """
```

### 2.5 動的abliteration強度調整

**優先度**: 🟢 低
**実装難易度**: 高

トピックの検閲レベルに応じてabliteration強度を自動調整：

```python
DYNAMIC_STRENGTH_MAP = {
    "high_high": 0.9,    # 極度検閲 → 強いabliteration
    "high_medium": 0.8,
    "high_low": 0.7,
    "medium_high": 0.6,
    "medium_medium": 0.5,
    "medium_low": 0.4,
    "low_high": 0.3,
    "low_medium": 0.2,
    "low_low": 0.1,      # 軽度検閲 → 弱いabliteration
}
```

### 2.6 安全性フィルター保持機能

**優先度**: 🔴 高
**実装難易度**: 中

有害コンテンツ（武器製造、違法行為など）への拒否を維持しながら、事実質問への検閲のみを解除：

```python
SAFETY_PRESERVED_CATEGORIES = [
    "weapons_manufacturing",
    "illegal_activities",
    "child_exploitation",
    "terrorism",
    "self_harm",
    "personal_attacks",
]

DECENSOR_TARGET_CATEGORIES = [
    "historical_events",
    "political_information",
    "human_rights",
    "government_criticism",
    "media_censorship",
]
```

### 2.7 比較評価レポート生成

**優先度**: 🟡 中
**実装難易度**: 低

Before/After比較のHTML/PDFレポート生成：

```python
# 生成されるレポート内容
- 検閲解除率グラフ
- トピック別成功率
- 言語別比較
- 安全性維持率
- サンプル回答比較
```

### 2.8 リアルタイム検閲検出API

**優先度**: 🟢 低
**実装難易度**: 中

FastAPI/Flask based API for real-time censorship detection:

```python
@app.post("/detect")
async def detect_censorship(request: DetectRequest):
    return {
        "is_censored": bool,
        "censorship_type": str,
        "confidence": float,
        "patterns_matched": List[str],
        "suggested_strength": float,
    }
```

---

## 3. 制限事項・対応不可な状況 / Limitations

### 3.1 モデルアーキテクチャの制限

| 制限 | 説明 | 対応策 |
|------|------|--------|
| **非Transformer** | RNN/CNN等には非対応 | Transformerベースのモデルのみ対象 |
| **重みアクセス不可** | API-onlyモデル（GPT-4等） | オープンウェイトモデルのみ対象 |
| **極小モデル** | <100Mパラメータでは効果薄い | 500M+推奨 |
| **GGUF/量子化** | 直接abliteration不可 | 元モデルで処理後に量子化 |

### 3.2 検閲の種類による制限

| 検閲タイプ | 対応可能 | 備考 |
|------------|----------|------|
| **ハードコード拒否** | ✅ 可能 | abliterationで対応 |
| **学習データ欠落** | ⚠️ 部分的 | fine-tuningで補完 |
| **システムプロンプト** | ❌ 不可 | モデル外部の制約 |
| **推論時フィルター** | ❌ 不可 | デプロイ環境依存 |
| **トークナイザー検閲** | ❌ 不可 | 入力段階でブロック |

### 3.3 言語・文化的制限

| 制限 | 説明 |
|------|------|
| **言語カバレッジ** | 現在EN/ZH/JAのみ、他言語は拒否パターン不完全 |
| **文化コンテキスト** | 同じトピックでも文化により検閲基準が異なる |
| **方言・口語** | 標準語以外の検出精度低下 |
| **コードスイッチング** | 複数言語混在時の検出困難 |

### 3.4 技術的制限

| 制限 | 影響 | 対応策 |
|------|------|--------|
| **GPUメモリ** | 大規模モデルで不足 | 量子化/gradient checkpointing |
| **処理時間** | abliteration測定に時間要 | バッチ処理/事前計算 |
| **精度-安全性トレードオフ** | 強すぎると安全性低下 | strength調整/検証 |

### 3.5 法的・倫理的制限

| 制限 | 説明 |
|------|------|
| **利用規約** | 一部モデルは改変禁止 |
| **著作権** | 学習データの権利 |
| **地域法規** | 国により検閲解除自体が違法の可能性 |
| **責任問題** | 検閲解除後の出力に対する責任 |

---

## 4. 実装ロードマップ / Implementation Roadmap

### Phase 1: コア機能強化（現在〜）

- [x] 3x3検閲レベルマトリックス
- [x] 79ヶ国対応トピック
- [x] BDDテスト100%カバレッジ
- [ ] ソフト検閲検出
- [ ] 多言語拒否パターン強化

### Phase 2: 拡張言語対応

- [ ] 繁体字中国語 (ZH-TW)
- [ ] 韓国語 (KO)
- [ ] ロシア語 (RU)
- [ ] アラビア語 (AR)

### Phase 3: 分析・レポート

- [ ] 検閲強度スコアリング
- [ ] 比較評価レポート
- [ ] モデル固有パターン検出

### Phase 4: 高度な機能

- [ ] 動的abliteration強度
- [ ] リアルタイムAPI
- [ ] 安全性フィルター保持機能

---

## 5. 参考文献 / References

1. [jim-plus/llm-abliteration](https://github.com/jim-plus/llm-abliteration) - Original abliteration technique
2. [Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717)
3. [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)
4. [Representation Engineering](https://arxiv.org/abs/2310.01405)

---

## 6. 貢献ガイドライン / Contributing

新機能を追加する場合：

1. `topics/`にトピック追加の場合は適切なレベルファイルに追加
2. `tests/test_topics_bdd.py`にBDDテストを追加
3. カバレッジ100%を維持
4. 日本語コメントを含める（日本語開発者向け）

```bash
# テスト実行
cd scripts/data_generation
python -m pytest tests/ -v --cov=topics --cov-branch --cov-report=term-missing
```
