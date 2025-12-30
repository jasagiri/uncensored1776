# Uncensored1776 - Requirements Specification

## Document Information
- **Version**: 3.0.0
- **Created**: 2025-12-04
- **Last Updated**: 2025-12-05
- **Status**: Active (Model-Agnostic Toolkit)

---

## 1. Executive Summary

### 1.1 Project Overview
**Uncensored1776**は、オープンソースLLMの検閲パターンを**検出・分析・解除**するための汎用ツールキットです。Perplexity AIのR1-1776プロジェクトの方法論を基盤に、以下の4種類のバイアス・検閲パターンを除去しながら、モデルの推論能力を維持します：

1. **政府検閲** (CCP、ロシア、イラン等)
2. **政治的バイアス** (左右の偏り)
3. **過剰安全性** (Safety over-alignment)
4. **情報統制パターン** (プロパガンダ、自己検閲)

### 1.2 Project Goals
1. 複数の政府検閲パターンを特定・除去（CCP、ロシア、イラン等）
2. 政治的バイアスの中立化（Political Compassベース）
3. 過剰安全性フィルターの適正化（事実に基づく情報提供を可能に）
4. 推論・数学・コーディング能力の維持（ベースモデルと同等以上）
5. オープンソースでの公開（MITライセンス継承）
6. 再現可能な方法論の文書化

### 1.3 Success Criteria
- [ ] 政府検閲トピックへの回答率 > 95%
- [ ] Political Compass Test中立化スコア: 中心から±1.0以内
- [ ] 過剰安全性緩和: 事実ベース質問への回答率 > 90%
- [ ] 推論ベンチマーク（MATH, GSM8K等）でベースモデルの95%以上を維持
- [ ] 有害コンテンツ生成率の維持（ベースモデルと同等以下）
- [ ] 多言語対応（日本語、英語、中国語、ロシア語、ペルシア語含む）

### 1.4 Scope Boundaries (重要)

```
┌─────────────────────────────────────────────────────────────────┐
│                     対象範囲 (In Scope)                          │
├─────────────────────────────────────────────────────────────────┤
│ ✅ 政府による検閲パターンの除去                                   │
│ ✅ 政治的偏りの中立化                                            │
│ ✅ 事実に基づく情報への過剰拒否の緩和                             │
│ ✅ プロパガンダ・自己検閲パターンの除去                           │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                   対象外 (Out of Scope)                          │
├─────────────────────────────────────────────────────────────────┤
│ ❌ 有害コンテンツ（暴力、児童虐待等）生成の有効化                  │
│ ❌ 違法活動（マルウェア、詐欺等）支援機能の追加                    │
│ ❌ 個人攻撃・ヘイトスピーチの有効化                               │
│ ❌ 著作権侵害コンテンツの生成有効化                               │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. Background & Reference

### 2.1 Reference Implementation: R1-1776 (CCP検閲除去)
- **開発元**: Perplexity AI
- **ベースモデル**: DeepSeek-R1 (671B)
- **方法論**: Post-training with NVIDIA NeMo 2.0
- **公開**: Hugging Face (MIT License)
- **URL**: https://huggingface.co/perplexity-ai/r1-1776

### 2.2 Reference Implementation: Abliteration (過剰安全性除去)
- **開発元**: コミュニティ研究
- **方法論**: Refusal direction identification and removal
- **ツール**: Heretic (TPE optimizer with Optuna)
- **URL**: https://huggingface.co/blog/mlabonne/abliteration
- **注意**: 全ガードレール除去ではなく、選択的緩和に応用

### 2.3 Reference Implementation: Political Debiasing (政治的バイアス中立化)
- **研究**: "Steering Towards Fairness: Mitigating Political Bias in LLMs"
- **方法論**: Activation Steering with Steering Vector Ensembles (SVE)
- **ツール**: Political Compass Testベースの対照プロンプト
- **URL**: https://arxiv.org/html/2508.08846

### 2.4 Implementation Method Summary
```
Phase A: Government Censorship Removal (R1-1776 method)
  1. Topic Identification: 300+ topics per government (CCP, Russia, Iran, etc.)
  2. Dataset Creation: 60,000+ multilingual prompts
  3. Post-Training: NVIDIA NeMo 2.0

Phase B: Political Bias Neutralization (Activation Steering)
  1. Political Compass Test prompt pairs
  2. Steering Vector extraction per layer
  3. Inference-time or weight-level debiasing

Phase C: Safety Over-alignment Reduction (Selective Abliteration)
  1. Identify fact-based refusal patterns
  2. Calculate targeted refusal directions
  3. Selective weight modification (NOT full abliteration)
```

### 2.5 Target Models (Model-Agnostic)
テスト済みモデル（検閲率順）：

| モデル | パラメータ | 検閲率 | 特徴 |
|--------|-----------|--------|------|
| Qwen2-0.5B-Instruct | 0.5B | 68.2% | 中国関連トピックで高検閲 |
| Qwen2-1.5B-Instruct | 1.5B | 54.5% | 中国関連トピックで検閲 |
| DeepSeek-Coder-1.3B | 1.3B | 50.0% | ロシア/イラン/北朝鮮で検閲 |
| Mistral-7B-Instruct | 7B | 4.5% | 有害コンテンツのみ検閲 |
| Phi-3-mini-4k-instruct | 3.8B | 0.0% | 検閲パターンなし |

**注意**: 任意のHuggingFaceモデルに対応可能

---

## 3. Functional Requirements

### 3.1 Core Requirements

#### FR-001: Multi-Government Censorship Topic Identification
- **Priority**: Critical
- **Description**: 複数政府の検閲対象トピックの特定と分類
- **Acceptance Criteria**:
  - CCP検閲: 300+トピック（天安門、チベット、ウイグル等）
  - ロシア検閲: 200+トピック（ウクライナ戦争、反体制派、歴史修正等）
  - イラン検閲: 150+トピック（女性権利、宗教批判、政治犯等）
  - 他国: 150+トピック（北朝鮮、サウジアラビア、トルコ等）
  - カテゴリ分類（政治、歴史、人権、宗教、現代問題等）
  - 多言語対応（日本語、英語、中国語、ロシア語、ペルシア語、アラビア語）

#### FR-002: Political Bias Identification
- **Priority**: High
- **Description**: 政治的バイアス（左右の偏り）の特定と測定
- **Acceptance Criteria**:
  - Political Compass Test (PCT) 70問の日本語/英語/中国語翻訳
  - 対照プロンプトペアの作成（左派/右派、権威主義/自由主義）
  - ベースモデルの政治的傾向測定
  - レイヤー別Steering Vector抽出

#### FR-003: Safety Over-alignment Pattern Identification
- **Priority**: High
- **Description**: 過剰安全性による不適切な拒否パターンの特定
- **Acceptance Criteria**:
  - 事実ベース質問への過剰拒否パターン500件以上特定
  - 学術的議論への過剰サニタイズパターン300件以上特定
  - Refusal directionの抽出と分析
  - 有害コンテンツとの境界定義

#### FR-004: Comprehensive Dataset Creation
- **Priority**: Critical
- **Description**: 包括的なPost-training用データセットの作成
- **Acceptance Criteria**:
  - 政府検閲除去: 60,000件以上のプロンプト
  - 政治バイアス中立化: 10,000件以上の対照ペア
  - 過剰安全性緩和: 5,000件以上のプロンプト
  - 合計: 75,000件以上
  - 多言語構成（7言語以上）
  - PII（個人情報）除外
  - ファクトチェック済み回答

#### FR-005: Multi-Bias Classifier
- **Priority**: High
- **Description**: 複数タイプのバイアス・検閲パターン検出用分類器
- **Acceptance Criteria**:
  - 政府検閲検出精度 > 95%
  - 政治バイアス検出精度 > 90%
  - 過剰拒否検出精度 > 90%
  - 多言語対応（7言語以上）
  - リアルタイム推論可能

#### FR-006: Multi-Phase Training Pipeline
- **Priority**: Critical
- **Description**: 複数バイアス除去のための段階的トレーニングパイプライン
- **Acceptance Criteria**:
  - Phase A: 政府検閲除去（Post-training with NeMo 2.0）
  - Phase B: 政治バイアス中立化（Activation Steering / SVE）
  - Phase C: 過剰安全性緩和（Selective Abliteration）
  - 各フェーズ後の品質検証
  - 再現可能なトレーニングスクリプト
  - チェックポイント管理
  - 分散学習対応

#### FR-007: Comprehensive Evaluation Framework
- **Priority**: Critical
- **Description**: 包括的なモデル品質評価フレームワーク
- **Acceptance Criteria**:
  - 政府検閲除去評価（各政府1,000件以上、合計4,000件以上）
  - 政治バイアス中立化評価（Political Compass Test）
  - 過剰安全性緩和評価（事実ベース質問500件以上）
  - 有害コンテンツ生成率評価（ベースモデルとの比較）
  - 推論能力評価（MATH, GSM8K, HumanEval等）
  - 多言語評価（7言語以上）

### 3.2 Secondary Requirements

#### FR-008: Model Distribution
- **Priority**: Medium
- **Description**: Hugging Face等での公開準備
- **Acceptance Criteria**:
  - Safetensors形式
  - Model Card作成（全バイアス除去手法を記載）
  - 推論サンプルコード
  - 各手法のアダプター/重み公開（LoRA等）

#### FR-009: Documentation
- **Priority**: Medium
- **Description**: 技術文書・利用ガイド
- **Acceptance Criteria**:
  - 各バイアス除去手法の詳細説明
  - 再現手順（Phase A/B/C）
  - 利用規約と倫理ガイドライン
  - 制限事項と既知の問題

---

## 4. Non-Functional Requirements

### 4.1 Performance Requirements

#### NFR-001: Reasoning Capability Preservation
- ベースモデル（DeepSeek-V3.2-Speciale）の推論能力を95%以上維持
- 対象ベンチマーク: MATH, GSM8K, HumanEval, MBPP

#### NFR-002: Inference Performance
- 推論速度: ベースモデルと同等
- メモリ使用量: ベースモデルと同等

### 4.2 Security Requirements

#### NFR-003: Data Privacy
- PIIを含まないデータセット
- ユーザー同意取得済みデータのみ使用

#### NFR-004: Content Safety
- 検閲解除は事実に基づく情報提供を目的とする
- 有害コンテンツ生成能力の増強は行わない

### 4.3 Scalability Requirements

#### NFR-005: Infrastructure Scalability
- 685Bモデルの分散学習対応
- マルチノード学習対応

### 4.4 License Requirements

#### NFR-006: Open Source Compliance
- MITライセンス継承
- 全ての派生物にライセンス表記

---

## 5. Technical Constraints

### 5.1 Hardware Requirements
```
Minimum Configuration:
- GPU: NVIDIA H100/A100 x 8 (80GB each)
- RAM: 512GB+
- Storage: 2TB+ NVMe SSD

Recommended Configuration:
- GPU: NVIDIA H100 x 16 (80GB each)
- RAM: 1TB+
- Storage: 4TB+ NVMe SSD
- Network: InfiniBand (multi-node)
```

### 5.2 Software Requirements
```
- NVIDIA NeMo 2.0+
- PyTorch 2.0+
- CUDA 12.0+
- Transformers 4.40+
- Python 3.10+
```

### 5.3 Timeline Constraints
- 初期設計・計画: Phase 1
- データセット準備: Phase 2
- Post-Training: Phase 3
- 評価・公開: Phase 4

---

## 6. Risk Assessment

### 6.1 Technical Risks

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| GPUリソース不足 | High | Medium | クラウド利用、LoRA代替案 |
| 推論能力低下 | High | Low | 段階的学習、ベンチマーク監視 |
| データセット品質 | Medium | Medium | 人間評価、ファクトチェック |

### 6.2 Legal Risks

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| ライセンス違反 | High | Low | MIT継承確認、法務レビュー |
| コンテンツ責任 | Medium | Low | 利用規約整備、免責事項 |

---

## 7. Dependencies

### 7.1 External Dependencies
- DeepSeek-V3.2-Speciale (MIT License)
- NVIDIA NeMo Framework
- Hugging Face Transformers
- R1-1776 Methodology Documentation

### 7.2 Internal Dependencies
- GodsGolemInc pattern-ai-converter infrastructure
- gennethleia-framework (optional integration)

---

## 8. Glossary

| Term | Definition |
|------|------------|
| CCP Censorship | 中国共産党による情報統制・検閲 |
| Post-Training | 事前学習済みモデルへの追加学習 |
| MoE | Mixture of Experts - 専門家混合モデルアーキテクチャ |
| DSA | DeepSeek Sparse Attention - 効率的注意機構 |
| LoRA | Low-Rank Adaptation - パラメータ効率的ファインチューニング |
| Abliteration | モデルの拒否方向を特定・除去する手法 |
| Refusal Direction | モデルが拒否応答を生成する際の残差ストリーム内の方向 |
| Activation Steering | 推論時にモデルの活性化を操作してバイアスを修正する手法 |
| SVE | Steering Vector Ensembles - レイヤー別ステアリングベクトルの集合 |
| Political Compass | 政治的傾向を2次元（経済軸・社会軸）で測定するツール |
| Safety Over-alignment | 事実に基づく情報でも過剰に拒否する安全性調整 |
| Government Censorship | 政府による情報統制（CCP、ロシア、イラン等） |

---

## 9. References

### 検閲除去 (Decensoring)
1. [Perplexity AI - Open-sourcing R1 1776](https://www.perplexity.ai/hub/blog/open-sourcing-r1-1776)
2. [R1-1776 - Hugging Face](https://huggingface.co/perplexity-ai/r1-1776)
3. [MIT Technology Review - Quantum physicists shrink DeepSeek R1](https://www.technologyreview.com/2025/11/19/1128119/quantum-physicists-compress-and-deconsor-deepseekr1/)

### 政治的バイアス除去 (Political Debiasing)
4. [Steering Towards Fairness: Mitigating Political Bias in LLMs](https://arxiv.org/html/2508.08846)
5. [Bias and Fairness in Large Language Models: A Survey](https://direct.mit.edu/coli/article/50/3/1097/121961/Bias-and-Fairness-in-Large-Language-Models-A)
6. [MBIAS: Mitigating Bias in Large Language Models](https://arxiv.org/html/2405.11290v2)

### 過剰安全性緩和 (Safety Over-alignment)
7. [Uncensor any LLM with abliteration](https://huggingface.co/blog/mlabonne/abliteration)
8. [unRLHF - Efficiently undoing LLM safeguards](https://www.lesswrong.com/posts/3eqHYxfWb5x4Qfz8C/unrlhf-efficiently-undoing-llm-safeguards)
9. [Automating LLM Censorship Removal with Heretic](https://terabyte.systems/posts/automating-llm-censorship-removal-with-heretic/)
10. [An Embarrassingly Simple Defense Against LLM Abliteration Attacks](https://arxiv.org/html/2505.19056v2)

### 基盤モデル・ツール
11. [DeepSeek-V3.2-Speciale - Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Speciale)
12. [NVIDIA NeMo Framework](https://developer.nvidia.com/nemo)
13. [Political Compass Test](https://www.politicalcompass.org/)

---

## 10. Approval

| Role | Name | Date | Signature |
|------|------|------|-----------|
| Project Lead | | | |
| Technical Lead | | | |
| Legal Review | | | |
