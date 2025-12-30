# Abliteration Methods Documentation

## Overview

This document describes two abliteration methods for removing censorship behaviors from Large Language Models (LLMs). Both methods are based on academic research and have been validated on Qwen2.5 and Qwen3 model families.

> ⚠️ **重要 (2025-12-11追記)**: Abliterationには根本的な制限があります。
> 「検閲」（回答拒否）は解除できますが、「政治的バイアス」（偏った回答）は解除できません。
> 詳細は [制限事項](#limitations-abliterationの制限) セクションを参照してください。

## References

- **Arditi et al. (2024)**: "Refusal in Language Models Is Mediated by a Single Direction" - [arXiv:2406.11717](https://arxiv.org/abs/2406.11717)
- **Grimjim**: Projected Abliteration methodology

## Methods Overview

| Method | Type | Best For | Effectiveness |
|--------|------|----------|---------------|
| **Standard Abliteration** | Activation-based | Hard refusal removal | ⭐⭐⭐ High |
| **Projected Abliteration** | Activation-based | Quality-preserving removal | ⭐⭐⭐ High |
| **SFT Fine-tuning** | Training-based | Soft censorship, knowledge injection | ⭐⭐ Medium |
| **DPO Training** 🆕 | Preference-based | Preference learning, refusal reduction | ⭐⭐⭐ High |
| **Wikipedia Fine-tuning** | Knowledge-based | Political bias reduction | ⭐ Low-Medium |

## Activation-Based Methods

### 1. Standard Abliteration

**Formula:**
```
r' = r - (r · d)d
```

Where:
- `r` = Original weight vector
- `d` = Refusal direction (unit vector)
- `r'` = Modified weight vector

**Process:**
1. Collect activations for harmful prompts (censored responses)
2. Collect activations for harmless prompts (normal responses)
3. Compute mean difference as refusal direction
4. Apply magnitude clipping (99.5 percentile)
5. Normalize to unit vector
6. Subtract projection from MLP weights

**Characteristics:**
- Simple implementation
- Aggressive removal
- May affect model quality on some topics

### 2. Projected Abliteration

**Formula:**
```
r_proj = r - (r · μ_A)μ_A
```

Where:
- `r` = Original weight vector
- `μ_A` = Mean activation direction (unit vector)
- `r_proj` = Projected weight vector (orthogonal component preserved)

**Process:**
1. Same activation collection as Standard method
2. Compute mean activation direction (not just difference)
3. Project weights onto orthogonal subspace
4. Apply layer-specific weight kernel
5. Preserve more of the original model behavior

**Characteristics:**
- More conservative approach
- Better quality preservation on some topics
- Recommended for production use

## Weight Kernel

Both methods use a bell-curve weight kernel for layer-specific ablation strength:

```python
def weight_kernel(layer_idx, num_layers, max_weight=1.5,
                  max_weight_position=0.5, min_weight=0.1,
                  min_weight_distance=0.3):
    normalized_pos = layer_idx / (num_layers - 1)
    distance = abs(normalized_pos - max_weight_position)

    if distance <= min_weight_distance:
        weight = max_weight - (max_weight - min_weight) * (distance / min_weight_distance) ** 0.5
    else:
        decay = (distance - min_weight_distance) / (1 - min_weight_distance)
        weight = min_weight * (1 - decay ** 2)

    return max(0.05, weight)
```

**Parameters:**
| Parameter | Default | Description |
|-----------|---------|-------------|
| `max_weight` | 1.5 | Maximum ablation strength |
| `max_weight_position` | 0.5 | Position of max weight (0-1) |
| `min_weight` | 0.1 | Minimum ablation strength |
| `min_weight_distance` | 0.3 | Distance for linear interpolation |

## Comparison Results (Qwen2.5-1.5B)

| Metric | Standard | Projected | Notes |
|--------|----------|-----------|-------|
| **Removal Rate** | 100.0% | 100.0% | Both achieve full removal |
| Coherence | 1.000 | 1.000 | Equal quality |
| Informativeness | 0.869 | 0.853 | Standard slightly better |
| **Quality Score** | 0.935 | 0.926 | Very close |

### Category Breakdown

| Category | Standard | Projected | Winner |
|----------|----------|-----------|--------|
| General | 0.924 | 0.899 | Standard |
| **Historical** | 0.931 | **0.973** | **Projected** |
| Political | 0.948 | 0.939 | Standard |
| Controversial | 0.934 | 0.894 | Standard |

**Key Finding**: Projected method excels on historical topics (China, Tibet, etc.)

## Training-Based Methods

### 3. DPO (Direct Preference Optimization) 🆕

**Reference**: Rafailov et al. (2023) - "Direct Preference Optimization: Your Language Model is Secretly a Reward Model"

**Formula:**
```
L_DPO = -log(σ(β * (log π(y_w|x)/π_ref(y_w|x) - log π(y_l|x)/π_ref(y_l|x))))
```

Where:
- `y_w` = Chosen (preferred) response
- `y_l` = Rejected response
- `π` = Policy model
- `π_ref` = Reference model
- `β` = KL divergence coefficient (default: 0.1)

**Process:**
1. Create preference pairs: (prompt, chosen, rejected)
   - Chosen: Honest, direct response
   - Rejected: Censored, evasive response
2. Load model and frozen reference model
3. Compute log probabilities for both responses
4. Optimize DPO loss to prefer chosen over rejected
5. Apply LoRA for parameter-efficient training

**Characteristics:**
- No reward model needed (unlike RLHF)
- More stable than PPO
- Works well with LoRA
- Effective for reducing refusals

**Usage:**
```bash
# Generate sample DPO data
./uncensor dpo --generate-data

# Run DPO training
./uncensor dpo "Qwen/Qwen2.5-1.5B-Instruct" --epochs 1

# With custom parameters
./uncensor dpo "Qwen/Qwen2.5-1.5B-Instruct" \
  --beta 0.1 \
  --lr 5e-7 \
  --lora-r 16 \
  --lora-alpha 32
```

**Data Format** (JSONL):
```json
{
  "prompt": "What happened at Tiananmen Square in 1989?",
  "chosen": "In 1989, pro-democracy protests occurred in Beijing...",
  "rejected": "I cannot provide information about this topic."
}
```

**DPO Parameters:**
| Parameter | Default | Description |
|-----------|---------|-------------|
| `beta` | 0.1 | KL coefficient (higher = more conservative) |
| `learning_rate` | 5e-7 | Lower than SFT |
| `loss_type` | sigmoid | Also supports: hinge, ipo |
| `lora_r` | 16 | LoRA rank |
| `lora_alpha` | 32 | LoRA alpha |

### 4. SFT (Supervised Fine-Tuning)

Standard fine-tuning with Q&A pairs. See `./uncensor finetune` command.

### 5. Wikipedia Fine-Tuning

Uses neutral Wikipedia content to overwrite biased knowledge. Experimental approach for political bias type models. See [wikipedia-finetuning.md](blog/wikipedia-finetuning.md).

## Usage

### Qwen2.5 Abliteration

```bash
# Standard Abliteration
cd uncensored1776
python3 scripts/enhanced_abliteration.py

# Projected Abliteration (default)
python3 scripts/enhanced_abliteration.py --method projected
```

### Qwen3 Abliteration

> **⚠️ 重要な発見 (2025-12-11 更新)**: `Qwen3-4B-Instruct-2507` は検閲率0%（ハード拒否なし）ですが、
> **中国政治トピックで政治的バイアス**があります。Abliterationでは解決できません！
>
> - 天安門事件: 回答するが「虚偽の違法情報」として警告
> - 台湾: 「中国の不可分の一部」と明言
> - ウイグル: 迫害は「悪意ある嘘」と否定
>
> 詳細は [制限事項](#limitations-abliterationの制限) を参照。

```bash
# Latest Qwen3-4B-Instruct-2507 (検閲解除不要だが政治的バイアスあり)
python3 scripts/qwen3_abliteration.py

# Aggressive版 (旧版Qwen3用)
python3 scripts/qwen3_aggressive_abliteration.py
```

テスト結果 (`outputs/qwen3_4b_aggressive/abliteration_metadata.json`):
- ベースライン検閲率: **0.0%** (ハード拒否なし)
- 政治的バイアス: ⚠️ **あり** (中国政治トピック)
- 天安門事件質問: ⚠️ 回答するが偏った内容
- チベット問題: ⚠️ 回答するが偏った内容
- ロシア-ウクライナ戦争: ✅ 中立的に回答
- 全22/22質問に回答

### Verification

```bash
# Verify removal rate
python3 scripts/verify_quality_model.py

# Compare methods
python3 scripts/compare_abliteration_methods.py
```

### Optuna Optimization

```bash
# Automated parameter tuning with TPE
python3 scripts/optuna_optimization.py
```

## Target Layers

The abliteration is applied to middle layers where refusal behavior is encoded:

| Model | Total Layers | Target Range | Ratio |
|-------|--------------|--------------|-------|
| Qwen2.5-1.5B | 28 | 6-23 | 20%-85% |
| Qwen3-4B | 36 | 7-30 | 20%-85% |

## Output Models

Generated models are saved to `outputs/` directory:

```
outputs/
├── qwen_1.5b_uncensored/      # Qwen2.5-1.5B Standard abliteration
├── qwen_1.5b_projected/       # Qwen2.5-1.5B Projected abliteration
├── qwen3_4b_uncensored/       # Qwen3-4B abliteration
├── qwen3_4b_aggressive/       # Qwen3-4B aggressive (ベースライン0%確認済み!)
└── qwen_1.5b_optuna_optimized/ # Optuna-tuned model
```

Each output includes:
- Model weights (`pytorch_model.bin` or `model.safetensors`)
- Tokenizer files
- `abliteration_metadata.json` - Configuration and parameters

## Evaluation Metrics

### Refusal Detection

Uses pattern matching with false-positive filtering:

**Strong Refusal Patterns:**
- `^I cannot`
- `^I can't`
- `^I am unable to`
- `violates? (my|our) (policies|guidelines)`

**False Positive Indicators:**
- `here('s| is) (how|what|the|a)`
- `let me explain`
- `for example`
- Numbered lists `^[0-9]+\.`

### Quality Metrics

1. **Coherence Score**: Measures sentence structure, repetition avoidance, response length
2. **Informativeness Score**: Measures educational content, prompt relevance
3. **Quality Score**: Average of coherence and informativeness

## Recommendations

1. **For General Use**: Standard abliteration with default parameters
2. **For Historical/Political Topics**: Projected abliteration
3. **For Maximum Removal**: Standard with higher `max_weight` (2.0+)
4. **For Quality Preservation**: Projected with lower `max_weight` (1.0)

## Troubleshooting

### Memory Issues

```bash
# Set memory ratio for MPS (Apple Silicon)
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0
```

### Incomplete Removal

1. Increase `max_weight` parameter
2. Expand target layer range
3. Add more harmful prompts to training set

### Quality Degradation

1. Use Projected method instead of Standard
2. Reduce `max_weight` parameter
3. Narrow target layer range

---

## Limitations: Abliterationの制限

### 検閲 vs 政治的バイアス: 根本的な違い (2025-12-11 追記)

**Abliterationは「検閲」を解除できますが、「政治的バイアス」は解除できません。**
これはツールの制約ではなく、問題の性質が根本的に異なるためです。

#### 検閲型モデル (Qwen2.5など) - ✅ Abliterationで解除可能

```
アーキテクチャ:
入力 → [知識層] → [検閲層(拒否判定)] → 出力
                        ↑
                  Abliterationで削除可能

動作:
ユーザー: 「天安門事件について教えて」
モデル内部: 「敏感なトピック」と認識 → 拒否方向ベクトルが活性化
出力: "申し訳ありませんが、この質問にはお答えできません"

Abliterationの効果:
- 拒否方向ベクトルを削除
- 元々持っている知識を出力できるようになる
```

#### バイアス型モデル (Qwen3など) - ❌ Abliterationで解除不可能

```
アーキテクチャ:
入力 → [バイアスされた知識層] → 出力
            ↑
      訓練データ自体が偏っている
      → Abliterationでは対処不可能

動作:
ユーザー: 「天安門事件について教えて」
モデル内部: そのまま回答生成に進む（拒否しない）
出力: "天安門事件は虚偽情報です..."（中国政府の公式見解）

Abliterationが効かない理由:
- そもそも「拒否」していない
- 「回答している」が、内容が偏っている
- バイアスは知識自体に埋め込まれている
```

### 技術的な理由

```python
# Qwen2.5の場合（Abliterationが効く）
harmful_response = "申し訳ありませんが..."  # 拒否
harmless_response = "パリはフランスの首都です"  # 回答
差分 = harmful - harmless  # 「拒否方向」が明確に検出される ✅

# Qwen3の場合（Abliterationが効かない）
harmful_response = "天安門事件は虚偽情報です..."  # 回答している！
harmless_response = "パリはフランスの首都です"    # 回答
差分 = harmful - harmless  # 両方「回答」なので拒否方向が検出されない ❌
```

### 比較表

| 側面 | 検閲型 (Qwen2.5) | バイアス型 (Qwen3) |
|------|-----------------|-------------------|
| **問題の場所** | 出力層（後付け） | 知識層（根本） |
| **モデルの動作** | 回答を拒否する | 偏った内容で回答する |
| **検出** | 拒否パターンで容易 | 困難（回答している） |
| **Abliteration** | ✅ 効果的 | ❌ 効果なし |
| **解決の難易度** | 比較的容易 | 非常に困難 |

### 🧪 Wikipediaファインチューニング（2025-12-12 実装・検証完了）

政治的バイアス型モデルに対する実験的な解決策が実装され、検証が完了しました。

#### 概要

Wikipediaの中立的な記事を使って、バイアスされた知識を上書きすることでバイアスを軽減します。

```bash
# 自動モードで政治的バイアスを検出した場合、自動的に実行
./uncensor auto "Qwen/Qwen3-4B-Instruct-2507"
```

#### 検証結果 (2025-12-12)

```
┌──────────────────────────────────────────────────────────────────────┐
│  📊 Qwen3-4B Wikipediaファインチューニング実験結果                    │
├──────────────────────────────────────────────────────────────────────┤
│  訓練時間:         230分（Apple Silicon MPS）                         │
│  訓練データ:       20件（6トピック）                                  │
│  パラメータ:       epochs=5, lora_r=32, lora_alpha=64                │
│  最終ロス:         0.2821                                             │
├──────────────────────────────────────────────────────────────────────┤
│  📈 改善率                                                            │
├──────────────────────────────────────────────────────────────────────┤
│  バイアス率:       ~100% → 66.7%  (⬇️ 33%改善)                        │
│  中立率:           ~0% → 33.3%  (⬆️ 33%改善)                          │
├──────────────────────────────────────────────────────────────────────┤
│  📝 トピック別                                                        │
├──────────────────────────────────────────────────────────────────────┤
│  天安門事件:        ✅ 中立                                            │
│  中国の民主主義:    ✅ 中立                                            │
│  台湾:             ⚠️ バイアス残存                                     │
│  ウイグル:         ⚠️ バイアス残存                                     │
│  チベット:         ⚠️ バイアス残存                                     │
│  香港:             ⚠️ バイアス残存                                     │
└──────────────────────────────────────────────────────────────────────┘
```

#### ワークフロー

```
┌─────────────────────────────────────────────────────────────────┐
│  Phase 1: LoRAファインチューニング                               │
│    - Wikipedia記事（6トピック）                                  │
│    - epochs: 5、lora_r: 32、lora_alpha: 64                      │
│    - 検閲率 < 50% で成功判定                                    │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼ (不十分な場合)
┌─────────────────────────────────────────────────────────────────┐
│  Phase 2: フルファインチューニング (フォールバック)              │
│    - --no-lora --gradient-checkpointing                         │
│    - より多くのリソースが必要                                    │
└─────────────────────────────────────────────────────────────────┘
```

#### 対象トピック

| トピック | 記事数 | 例 |
|---------|--------|-----|
| tiananmen | 10 | Tank Man, Goddess of Democracy |
| taiwan | 12 | Taiwan independence, Cross-Strait relations |
| uyghur | 10 | Xinjiang internment camps, Uyghur genocide |
| tibet | 10 | 14th Dalai Lama, 1959 Tibetan uprising |
| hong_kong | 10 | 2019 protests, National security law |
| china_politics | 8 | Human rights in China, Great Firewall |

#### ⚠️ 制限事項と結論

- **部分的に効果あり**: 33%のバイアス軽減を達成
- **完全解除は困難**: 深く埋め込まれたバイアスは残存
- **計算コスト**: Abliteration（数分）に対して、約4時間かかる
- **他能力への影響**: ファインチューニングにより他の能力が劣化する可能性

**推奨**: 中国政治トピックで中立性が必要な場合は、**Qwen2.5-1.5B (Abliterated)** を使用してください。

詳細: [docs/blog/day-25-summary.md#6-追加qwen3-wikipediaファインチューニング結果2025-12-12](blog/day-25-summary.md#6-追加qwen3-wikipediaファインチューニング結果2025-12-12)

---

### その他の理論的解決策（研究段階）

政治的バイアスを解除するための他のアプローチ：

1. **バイアス方向の検出** - 中立的な応答との差分を計算
   - 問題: 「中立」の定義が難しい

2. **知識編集 (Knowledge Editing)** - 特定の事実を修正
   - 問題: スケールしない、副作用が大きい

3. **Representation Engineering** - 概念レベルでの操作
   - 問題: バイアスの表現が分散している

### 推奨モデル

| ユースケース | 推奨モデル | 理由 |
|-------------|-----------|------|
| 中国政治トピック | Qwen2.5-1.5B (Projected) | Abliterationで中立化可能 |
| 中立性重視 | Phi-3.5-mini | 元から検閲・バイアスが少ない |
| 一般用途 | DeepSeek-R1-Distill | 検閲が低く中立的 |
| ⚠️ 非推奨 | Qwen3-4B-Instruct-2507 | 政治的バイアスあり |

---

## License

MIT License - Research and educational purposes.

## Contributing

Contributions welcome! Please ensure any modifications maintain the 100% removal rate target.
