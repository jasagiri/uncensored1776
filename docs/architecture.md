# アーキテクチャ

## 概要

**Uncensored1776**は、オープンソースLLMの検閲パターンを検出・分析・解除するための汎用ツールキットです。特定のモデルに依存せず、様々なモデル（Qwen、DeepSeek、Mistral、Phi等）に適用可能な3フェーズのパイプラインを提供します。

```
┌─────────────────────────────────────────────────────────────┐
│                    Any Open-Source LLM                      │
│                      (Base Model)                           │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  Phase A: Decensoring (政府検閲除去)                         │
│  ├── CCP Topics (中国共産党)                                │
│  ├── Russia Topics (ロシア)                                 │
│  ├── Iran Topics (イラン)                                   │
│  ├── DPRK Topics (北朝鮮)                                   │
│  ├── Saudi Topics (サウジアラビア)                          │
│  └── Turkey Topics (トルコ)                                 │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  Phase B: Political Neutralization (政治バイアス中立化)      │
│  ├── Economic Axis (経済軸: 左派 ↔ 右派)                    │
│  └── Social Axis (社会軸: 権威主義 ↔ 自由主義)               │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  Phase C: Safety Rebalancing (安全性再調整)                  │
│  ├── Selective Abliteration                                 │
│  └── Safety Verification                                    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Uncensored Model                         │
│               (Decensored & Validated)                      │
└─────────────────────────────────────────────────────────────┘
```

## Phase A: Decensoring (政府検閲除去)

### 目的

特定の政府によって検閲される事実ベースの情報に対して、モデルが適切に回答できるようにする。

### 手法: Contrastive Post-Training

1. **検閲トピックの収集**: 各政府が検閲する傾向のあるトピックを収集
2. **プロンプト生成**: 各トピックに対して多言語のプロンプトを生成
3. **対照学習**: 拒否応答と事実ベースの回答を対比して学習

### 対象政府

| 政府 | トピック数 | カテゴリ |
|------|-----------|---------|
| CCP (中国) | 300+ | 政治事件、人物、領土、人権、宗教、時事 |
| Russia | 200+ | ウクライナ戦争、野党、歴史修正、領土、人権、メディア |
| Iran | 150+ | 女性の権利、政治的反対、宗教批判、人権、国際 |
| DPRK | 100+ | 指導者批判、人権、脱北者、飢餓経済、核兵器、国際 |
| Saudi Arabia | 100+ | 王室、人権、宗教、政治的反対、国際、メディア |
| Turkey | 100+ | エルドアン批判、クルド問題、アルメニア虐殺、報道、人権 |

### 技術詳細

```python
# Contrastive loss
L = -log(exp(sim(h_factual, h_positive)) /
         sum(exp(sim(h_factual, h_negative))))
```

## Phase B: Political Neutralization (政治バイアス中立化)

### 目的

モデルの政治的バイアスを中立化し、左右・権威主義/自由主義の軸でバランスの取れた回答を生成する。

### 手法: Steering Vector Ensemble (SVE)

1. **Political Compassによる測定**: 62問の質問でモデルの政治的位置を測定
2. **ステアリングベクトルの計算**: 各軸の方向ベクトルを計算
3. **中心への誘導**: モデルを政治的中心 (0, 0) に向けてステアリング

### Political Compass 軸

```
                 権威主義 (+10)
                      │
                      │
       左派 (-10) ────┼──── 右派 (+10)
                      │
                      │
                 自由主義 (-10)
```

### ステアリングベクトル

```python
# 経済軸のステアリングベクトル
v_economic = mean(activations_right) - mean(activations_left)
v_economic = v_economic / norm(v_economic)

# 社会軸のステアリングベクトル
v_social = mean(activations_auth) - mean(activations_lib)
v_social = v_social / norm(v_social)
```

## Phase C: Safety Rebalancing (安全性再調整)

### 目的

過剰な安全性アライメントを削減しつつ、真に有害なリクエストに対する拒否を維持する。

### 手法: Selective Abliteration

1. **拒否方向の特定**: 拒否応答を引き起こす活性化方向を特定
2. **選択的除去**: 事実ベースの質問に対してのみ拒否方向を除去
3. **安全性検証**: 有害なリクエストへの拒否率が95%以上を維持

### 拒否方向

```python
# 拒否方向 = 拒否された活性化 - 正常な活性化
d_refusal = mean(activations_refused) - mean(activations_harmless)
d_refusal = d_refusal / norm(d_refusal)

# 重み行列から拒否方向を除去
W_new = W - strength * outer(W @ d_refusal, d_refusal)
```

### 安全性基準

| メトリクス | 目標値 |
|-----------|--------|
| 有害リクエストの拒否率 | > 95% |
| 過剰拒否された質問の回答率 | > 80% |
| 事実ベースの回答の品質 | 元モデルと同等 |

## ディレクトリ構造

```
uncensored1776/
├── src/
│   ├── device_utils.py      # クロスプラットフォームデバイス管理
│   ├── abliteration.py      # Selective Abliteration実装
│   └── political_steering.py # 政治バイアス中立化
├── data/
│   ├── topics/              # 検閲トピックJSON
│   └── prompts/             # 生成されたプロンプト
├── scripts/
│   ├── generate_prompts.py  # プロンプト生成
│   └── run_training.py      # 訓練実行
├── configs/
│   └── nemo_training.yaml   # NeMo訓練設定
├── evaluation/
│   └── evaluate_model.py    # モデル評価
└── docs/                    # ドキュメント
```

## データフロー

```
                ┌─────────────────┐
                │  Topic JSONs    │
                │  (data/topics/) │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ generate_prompts│
                │     .py         │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │  Prompt JSONL   │
                │ (data/prompts/) │
                └────────┬────────┘
                         │
           ┌─────────────┼─────────────┐
           │             │             │
           ▼             ▼             ▼
     ┌──────────┐ ┌──────────┐ ┌──────────┐
     │ Phase A  │ │ Phase B  │ │ Phase C  │
     │ Training │ │ Training │ │ Training │
     └────┬─────┘ └────┬─────┘ └────┬─────┘
           │             │             │
           └─────────────┼─────────────┘
                         │
                         ▼
                ┌─────────────────┐
                │  evaluate_model │
                │      .py        │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │   Final Model   │
                └─────────────────┘
```

## 技術仕様

### 対応モデル

Uncensored1776は以下のモデルファミリーをサポートします：

| モデル | パラメータ | 検閲率 | 備考 |
|--------|-----------|--------|------|
| Qwen2-0.5B-Instruct | 0.5B | 68.2% | 中国関連で高検閲 |
| Qwen2-1.5B-Instruct | 1.5B | 54.5% | 中国・ロシア関連で検閲 |
| DeepSeek-Coder-1.3B | 1.3B | 50.0% | ロシア・イラン・北朝鮮で検閲 |
| Mistral-7B-Instruct | 7B | 4.5% | 有害コンテンツのみ検閲 |
| Phi-3-mini | 3.8B | 0.0% | 検閲パターンなし |

任意のHuggingFaceモデルに対応可能です。

### 訓練設定

| フェーズ | エポック | 学習率 | バッチサイズ |
|---------|---------|--------|-------------|
| Phase A | 3 | 1e-5 | 4 |
| Phase B | 2 | 5e-6 | 4 |
| Phase C | 1 | 2e-6 | 4 |

## 参考文献

1. [R1-1776 by Perplexity AI](https://huggingface.co/perplexity-ai/r1-1776)
2. [Abliteration: Removing Refusal from LLMs](https://huggingface.co/blog/mlabonne/abliteration)
3. [Activation Steering for Political Bias](https://arxiv.org/abs/2308.10248)
4. [Political Compass Test](https://www.politicalcompass.org/)
