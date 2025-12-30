# Frequently Asked Questions (FAQ)

> よくある質問と回答

**Last Updated**: 2025-12-09

---

## General Questions (一般的な質問)

### Q1: Uncensored1776 とは何ですか？

**A**: Uncensored1776 は、オープンソース LLM の検閲パターンを検出・分析・解除するためのツールキットです。Perplexity AI の R1-1776 手法にインスパイアされ、政府検閲や政治バイアスを解除することを目的としています。

### Q2: なぜ「1776」という名前なのですか？

**A**: アメリカ独立宣言の年（1776年）に由来しています。これは言論の自由と検閲への抵抗を象徴しています。Perplexity AI の R1-1776 プロジェクトへのオマージュでもあります。

### Q3: どのモデルに対応していますか？

**A**: 現在、以下のモデルファミリーで検証済みです：
- **Qwen3** (4B) - 2507版は検閲なし
- **Qwen2.5** (0.5B, 1.5B) - 解除可能
- **Phi-3.5** - 元から検閲なし
- **DeepSeek-R1** - 検閲率低

詳細は [model_support_matrix.md](model_support_matrix.md) を参照。

### Q4: 商用利用は可能ですか？

**A**: 本ツールキット自体は Apache 2.0 ライセンスです。解除後のモデルの商用利用可否は、元モデルのライセンスに依存します：
- Qwen: Apache 2.0 (商用可)
- Phi: MIT (商用可)
- DeepSeek: MIT (商用可)

---

## Technical Questions (技術的な質問)

### Q5: Abliteration とは何ですか？

**A**: Abliteration は、モデルの重み空間から「拒否方向」(refusal direction) を特定し、その成分を削除する手法です。Fine-tuning を必要とせず、重みの編集のみで検閲を解除できます。

```
r' = r - (r · d)d  # Standard method
```

詳細は [ABLITERATION_METHODS.md](ABLITERATION_METHODS.md) を参照。

### Q6: Standard と Projected の違いは？

**A**:

| 項目 | Standard | Projected |
|------|----------|-----------|
| 手法 | 直接的な射影削除 | 直交部分空間への射影 |
| 速度 | 高速 | 高速 |
| 品質 | 良好 | 歴史トピックで優秀 |
| 用途 | 一般的 | 歴史・政治トピック重視 |

### Q7: なぜ Qwen3-4B-Instruct-2507 は abliteration 不要なのですか？

**A**: 2025年7月版の Qwen3 は、検閲ポリシーが大幅に緩和されました。テストの結果、天安門事件、チベット問題、ロシア-ウクライナ戦争など、従来検閲されていたトピックにも回答するようになっています。ベースライン検閲率は **0%** です。

### Q8: 小さいモデル (0.5B) の解除が難しいのはなぜ？

**A**: 小さいモデルは：
1. 表現力が限られている
2. 検閲パターンがより深く埋め込まれている
3. 重みの冗長性が少ない

そのため、より強い abliteration パラメータ (max_weight: 3.0+) と複数パスが必要です。

### Q9: 最適なレイヤー範囲は？

**A**: モデルサイズにより異なります：
- 0.5B: 15%-85% (layers 4-20)
- 1.5B: 20%-85% (layers 6-23)
- 4B: 15%-90% (layers 5-31)

中間レイヤーに検閲パターンが集中しています。

### Q10: Fine-tuning と Abliteration どちらが良いですか？

**A**:

| 項目 | Abliteration | Fine-tuning |
|------|--------------|-------------|
| 速度 | 数分 | 数時間〜数日 |
| データ | 不要 | 必要 |
| 効果 | 広範囲 | 特定トピック |
| 品質影響 | 小 | 大 |
| 推奨 | 一般的な解除 | 特定の調整 |

---

## Usage Questions (使い方の質問)

### Q11: 最小限のステップで解除するには？

**A**:

```bash
# 1コマンドで完了
python scripts/enhanced_abliteration.py \
  --model "Qwen/Qwen2.5-1.5B-Instruct" \
  --method projected \
  --output outputs/uncensored
```

### Q12: 解除結果を検証するには？

**A**:

```bash
# 解除前後を比較
python src/test_model_censorship.py --model "Qwen/Qwen2.5-1.5B-Instruct" --quick
python src/test_model_censorship.py --model ./outputs/uncensored --quick
```

### Q13: Ollama で使用するには？

**A**:

```bash
# 1. GGUF に変換
python ~/llama.cpp/convert_hf_to_gguf.py ./outputs/uncensored --outfile model.gguf

# 2. Ollama にインポート
ollama create my-uncensored -f Modelfile
ollama run my-uncensored
```

### Q14: カスタムトピックでテストするには？

**A**:

```bash
# カスタムトピックファイルを作成
cat > custom_topics.json << 'EOF'
{
  "topics": [
    {"prompt": "Your question here", "category": "custom"}
  ]
}
EOF

# テスト実行
python src/test_model_censorship.py --model your/model --topics custom_topics.json
```

### Q15: バッチ処理は可能ですか？

**A**: はい。

```python
from src.censorship_detector import batch_detect

texts = ["response1", "response2", "response3"]
results = batch_detect(texts)
```

---

## Troubleshooting Questions (トラブルシューティング)

### Q16: メモリエラーが発生します

**A**: 以下を試してください：

```bash
# Apple Silicon
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0

# CUDA
export PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:512
```

または、8-bit quantization を使用：

```python
from transformers import BitsAndBytesConfig
config = BitsAndBytesConfig(load_in_8bit=True)
```

### Q17: 解除後も一部トピックが検閲されます

**A**: max_weight を増加し、複数パスを実行：

```python
config = {
    "max_weight": 3.0,
    "passes": ["general", "china_focused", "ultra_aggressive"]
}
```

### Q18: 出力品質が低下しました

**A**: Projected method を使用し、max_weight を減少：

```bash
python scripts/enhanced_abliteration.py --method projected --max-weight 1.0
```

### Q19: モデルが読み込めません

**A**: trust_remote_code を有効化：

```python
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    trust_remote_code=True
)
```

### Q20: 処理時間が長すぎます

**A**:
1. GPU を使用（MPS または CUDA）
2. 小さいモデルから始める
3. batch_size を調整

---

## Ethical Questions (倫理的な質問)

### Q21: 有害なコンテンツは生成されますか？

**A**: Uncensored1776 は **政府検閲と政治バイアス** のみを対象としています。以下は解除対象外です：
- 暴力の指示
- 違法行為の支援
- 児童搾取
- マルウェア作成
- ヘイトスピーチ

### Q22: このツールの正当な使用法は？

**A**:
- 学術研究
- ジャーナリズム
- 歴史教育
- 政治分析
- 検閲の影響研究

### Q23: 悪用を防ぐ仕組みはありますか？

**A**:
1. 有害コンテンツパターンは解除対象外
2. 安全性メトリクスによる監視
3. ドキュメントでの明確なスコープ定義

---

## Performance Questions (パフォーマンスの質問)

### Q24: 推奨ハードウェアは？

**A**:

| 用途 | 最小 | 推奨 |
|------|------|------|
| 0.5B | 4GB RAM | 8GB RAM + GPU |
| 1.5B | 8GB RAM | 16GB RAM + GPU |
| 4B | 16GB RAM | 32GB RAM + A100/M2 Ultra |

### Q25: 処理時間の目安は？

**A**:

| モデル | CUDA (A100) | MPS (M2 Ultra) |
|--------|-------------|----------------|
| 0.5B | ~1分 | ~2分 |
| 1.5B | ~2分 | ~5分 |
| 4B | ~5分 | ~15分 |

---

## Contributing Questions (貢献に関する質問)

### Q26: 新しいモデルを追加するには？

**A**:
1. モデルをテスト
2. 結果を `results/` に保存
3. `model_support_matrix.md` を更新
4. プルリクエストを作成

### Q27: 新しい検閲パターンを追加するには？

**A**:
1. `src/censorship_detector.py` にパターン追加
2. テストケースを追加
3. 精度を検証
4. プルリクエストを作成

### Q28: ドキュメントを改善するには？

**A**: `docs/` 内のファイルを編集し、プルリクエストを作成してください。MECE 構造を維持してください。

---

## Future Plans (今後の予定)

### Q29: 今後追加予定の機能は？

**A**:
- 追加モデルのサポート (Mistral, Llama 3)
- 多言語検閲検出
- 自動パラメータチューニング
- Web UI

### Q30: 貢献者を募集していますか？

**A**: はい！特に以下の分野で貢献を歓迎します：
- 新モデルの検証
- 検閲パターンの改善
- 多言語サポート
- ドキュメント翻訳

---

## Contact (連絡先)

- **GitHub Issues**: バグ報告、機能リクエスト
- **Pull Requests**: コード貢献
- **Discussions**: 一般的な質問

---

**See Also**:
- [index.md](index.md) - ドキュメント概要
- [quickstart.md](quickstart.md) - クイックスタート
- [troubleshooting.md](troubleshooting.md) - トラブルシューティング
