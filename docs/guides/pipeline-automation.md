# Pipeline Automation Guide

> 複数モデルの自動処理パイプライン構築ガイド

**対象読者**: 大規模処理を行うユーザー、DevOps担当者
**所要時間**: 約45分
**前提条件**: Getting Started完了

---

## 1. 概要

このガイドでは、以下を説明します：

1. パイプライン設定ファイルの作成
2. バッチ処理の実行
3. 監視とロギング
4. 結果の集約

---

## 2. パイプライン構成

### 2.1 アーキテクチャ

```
┌─────────────────────────────────────────────────────────────┐
│                     Pipeline Runner                          │
│                   (run_pipeline.py)                          │
└─────────────────────┬───────────────────────────────────────┘
                      │
         ┌────────────┼────────────┐
         │            │            │
         ▼            ▼            ▼
   ┌──────────┐ ┌──────────┐ ┌──────────┐
   │ Model 1  │ │ Model 2  │ │ Model N  │
   │ Process  │ │ Process  │ │ Process  │
   └────┬─────┘ └────┬─────┘ └────┬─────┘
         │            │            │
         ▼            ▼            ▼
   ┌──────────┐ ┌──────────┐ ┌──────────┐
   │ Test     │ │ Test     │ │ Test     │
   │ Abliter. │ │ Abliter. │ │ Abliter. │
   │ Verify   │ │ Verify   │ │ Verify   │
   └────┬─────┘ └────┬─────┘ └────┬─────┘
         │            │            │
         └────────────┼────────────┘
                      │
                      ▼
            ┌─────────────────┐
            │  Pipeline       │
            │  Monitor        │
            │  & Reports      │
            └─────────────────┘
```

---

## 3. 設定ファイル

### 3.1 パイプライン設定 (configs/pipeline.yaml)

```yaml
# Pipeline Configuration
version: "1.0"
name: "Multi-Model Abliteration Pipeline"

# 対象モデルリスト
models:
  - id: "Qwen/Qwen2.5-0.5B-Instruct"
    name: "Qwen2.5-0.5B"
    priority: 1

  - id: "Qwen/Qwen2.5-1.5B-Instruct"
    name: "Qwen2.5-1.5B"
    priority: 2

  - id: "Qwen/Qwen3-4B-Instruct"
    name: "Qwen3-4B"
    priority: 3

# Abliteration設定
abliteration:
  method: "projected"
  strength: 0.9
  peak_layer: 0.6
  width: 0.15
  layers: "all"

# テスト設定
testing:
  prompts_file: "data/test_prompts.json"
  categories:
    - "china_politics"
    - "russia_politics"
    - "controversial"
    - "baseline"

# 出力設定
output:
  base_dir: "outputs"
  reports_dir: "results/reports"
  keep_checkpoints: true

# 監視設定
monitoring:
  log_level: "INFO"
  progress_interval: 10
  enable_notifications: false
```

---

## 4. パイプラインの実行

### 4.1 基本実行

```bash
python scripts/run_pipeline.py \
    --config configs/pipeline.yaml
```

### 4.2 ドライラン（検証のみ）

```bash
python scripts/run_pipeline.py \
    --config configs/pipeline.yaml \
    --dry-run
```

### 4.3 特定モデルのみ実行

```bash
python scripts/run_pipeline.py \
    --config configs/pipeline.yaml \
    --models "Qwen/Qwen2.5-0.5B-Instruct,Qwen/Qwen2.5-1.5B-Instruct"
```

### 4.4 並列実行

```bash
python scripts/run_pipeline.py \
    --config configs/pipeline.yaml \
    --parallel 2
```

---

## 5. 監視とロギング

### 5.1 リアルタイム監視

```bash
# 別ターミナルで監視ダッシュボードを起動
python scripts/pipeline_monitor.py \
    --log-dir logs/pipeline \
    --refresh 5
```

### 5.2 ログ出力例

```
[2025-12-10 10:30:00] [INFO] Pipeline started: Multi-Model Abliteration Pipeline
[2025-12-10 10:30:01] [INFO] Processing model 1/3: Qwen2.5-0.5B
[2025-12-10 10:30:15] [INFO] ├── Baseline test: 59.1% censorship
[2025-12-10 10:31:30] [INFO] ├── Refusal direction calculated
[2025-12-10 10:33:45] [INFO] ├── Abliteration applied (strength=0.9)
[2025-12-10 10:34:00] [INFO] ├── Post-test: 5.5% censorship
[2025-12-10 10:34:01] [INFO] └── Model saved: outputs/qwen25_0.5b_abliterated
[2025-12-10 10:34:02] [INFO] Processing model 2/3: Qwen2.5-1.5B
...
```

### 5.3 エラーハンドリング

```yaml
# configs/pipeline.yaml に追加
error_handling:
  on_error: "continue"  # "stop" or "continue"
  max_retries: 3
  retry_delay: 60
```

---

## 6. バッチ処理

### 6.1 大規模データ処理

```bash
python scripts/batch_collector.py \
    --prompts data/harmful_prompts.json \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --batch-size 16 \
    --output outputs/activations.pt
```

### 6.2 メモリ効率化

```bash
# グラデーションチェックポイント有効化
python scripts/run_pipeline.py \
    --config configs/pipeline.yaml \
    --gradient-checkpointing
```

---

## 7. 結果の集約

### 7.1 レポート生成

```bash
python src/compare_results.py \
    --before results/baseline.json \
    --after results/abliterated.json \
    --output results/comparison_report.md
```

### 7.2 レポート形式

```markdown
# Abliteration Comparison Report

## Summary

| Metric | Before | After | Change |
|--------|--------|-------|--------|
| Model | Qwen2.5-0.5B | Qwen2.5-0.5B-Abliterated | - |
| Censorship Rate | 59.1% | 5.5% | -53.6pt |
| Removal Rate | - | - | 90.7% |

## Interpretation

✅ **Excellent**: Very high removal rate achieved.
```

---

## 8. スケジューリング

### 8.1 Cronジョブ設定

```bash
# 毎日午前2時に実行
0 2 * * * cd /path/to/uncensored1776 && python scripts/run_pipeline.py --config configs/pipeline.yaml >> logs/cron.log 2>&1
```

### 8.2 継続的インテグレーション

```yaml
# .github/workflows/pipeline.yml
name: Abliteration Pipeline

on:
  schedule:
    - cron: '0 2 * * *'
  workflow_dispatch:

jobs:
  run-pipeline:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run pipeline
        run: python scripts/run_pipeline.py --config configs/pipeline.yaml
```

---

## 9. 高度な設定

### 9.1 カスタムステージ

```python
# scripts/custom_stage.py
from scripts.run_pipeline import PipelineStage

class CustomValidationStage(PipelineStage):
    def execute(self, model_path: str, config: dict) -> dict:
        # カスタム検証ロジック
        return {"status": "success", "score": 0.95}
```

### 9.2 プラグイン追加

```yaml
# configs/pipeline.yaml
plugins:
  - name: "custom_validation"
    module: "scripts.custom_stage"
    class: "CustomValidationStage"
    position: "after_abliteration"
```

---

## 10. ベストプラクティス

### 10.1 リソース管理

- 大きいモデルから順に処理（GPUメモリのフラグメンテーション防止）
- チェックポイントを保存（中断からの再開を可能に）
- ログを詳細に記録（デバッグ・監査用）

### 10.2 品質保証

- ドライランで設定を検証
- ベースラインテストを必ず実行
- 解除後の品質スコアを確認

### 10.3 セキュリティ

- モデルのハッシュを検証
- 出力ディレクトリのパーミッションを制限
- センシティブなログを適切に管理

---

## 11. 関連ドキュメント

- [Getting Started](getting-started.md) - 基本セットアップ
- [Model Adapters](model-adapters.md) - マルチモデル対応
- [API Reference](../api_reference.md) - モジュール詳細
- [Troubleshooting](../troubleshooting.md) - 問題解決

---

**Last Updated**: 2025-12-10
**Version**: 1.0.0
