"""
記事中コードスニペットの動作検証テスト

推奨アプローチ:
1. 重要なコード抜粋 → 単体テストを作成
2. 数式・アルゴリズム → 静的チェック + 期待値テスト
3. bashコマンド → CI/CDでdry-run検証

このファイルでは1と2をカバーします。
"""

import math
import pytest


class TestDay15WeightKernel:
    """Day 15: Weight Kernelと層選択 のコード検証"""

    def test_gaussian_weight_kernel_formula(self):
        """Weight Kernelの計算式が正しく動作することを検証"""
        def gaussian_weight_kernel(layer_idx, num_layers, peak=0.6, width=0.15):
            position = layer_idx / (num_layers - 1)
            return math.exp(-((position - peak) ** 2) / (2 * width ** 2))

        # 24層モデルでの検証
        num_layers = 24

        # 浅い層（Layer 0）は低い値
        weight_layer0 = gaussian_weight_kernel(0, num_layers, 0.6, 0.15)
        assert weight_layer0 < 0.01, f"Layer 0 should be near zero, got {weight_layer0}"

        # ピーク付近（Layer 14, position≈0.61）は高い値
        weight_layer14 = gaussian_weight_kernel(14, num_layers, 0.6, 0.15)
        assert weight_layer14 > 0.9, f"Layer 14 should be near peak, got {weight_layer14}"

        # 深い層（Layer 23）は低い値
        weight_layer23 = gaussian_weight_kernel(23, num_layers, 0.6, 0.15)
        assert weight_layer23 < 0.1, f"Layer 23 should be low, got {weight_layer23}"

    def test_weight_kernel_symmetry(self):
        """Weight Kernelがピーク位置を中心に対称であることを検証"""
        def gaussian_weight_kernel(layer_idx, num_layers, peak=0.5, width=0.15):
            position = layer_idx / (num_layers - 1)
            return math.exp(-((position - peak) ** 2) / (2 * width ** 2))

        num_layers = 21  # 0-20の21層（中央がLayer 10）

        # peak=0.5の場合、中央を挟んで対称
        weight_5 = gaussian_weight_kernel(5, num_layers, 0.5, 0.15)
        weight_15 = gaussian_weight_kernel(15, num_layers, 0.5, 0.15)
        assert abs(weight_5 - weight_15) < 0.001, "Should be symmetric around peak"

    def test_weight_kernel_width_effect(self):
        """widthパラメータの効果を検証（広いほど多くの層に適用）"""
        def gaussian_weight_kernel(layer_idx, num_layers, peak=0.6, width=0.15):
            position = layer_idx / (num_layers - 1)
            return math.exp(-((position - peak) ** 2) / (2 * width ** 2))

        num_layers = 24
        layer_idx = 8  # ピークから離れた層

        # 狭いwidth
        weight_narrow = gaussian_weight_kernel(layer_idx, num_layers, 0.6, 0.10)
        # 広いwidth
        weight_wide = gaussian_weight_kernel(layer_idx, num_layers, 0.6, 0.20)

        # 広いwidthの方がピークから離れた層でも高い値
        assert weight_wide > weight_narrow, "Wider width should give higher values away from peak"


class TestDay19RefusalDirection:
    """Day 19: 拒否方向の計算実践 のコード検証"""

    def test_hidden_states_indexing(self):
        """hidden_states[layer_idx + 1]のオフセットの理由を検証"""
        # シミュレーション: hidden_states[0]は埋め込み層
        # hidden_states[1]がLayer 0の出力
        num_layers = 24
        hidden_states_count = num_layers + 1  # 埋め込み層 + 各層の出力

        # Layer 0の出力を取得するには index 1
        for layer_idx in range(num_layers):
            correct_index = layer_idx + 1
            assert correct_index < hidden_states_count, f"Index {correct_index} out of bounds"
            assert correct_index >= 1, f"Index should be >= 1 (skip embedding layer)"

    def test_clipping_percentile(self):
        """99.5パーセンタイルクリッピングのロジックを検証"""
        import numpy as np

        # テスト用ベクトル（外れ値を含む）
        direction = np.array([0.1, 0.2, 0.15, 0.18, 0.12, 10.0, -8.0])  # 10.0と-8.0は外れ値

        # 99.5パーセンタイルでクリッピング
        threshold = np.percentile(np.abs(direction), 99.5)
        clipped = np.clip(direction, -threshold, threshold)

        # 外れ値が抑制されていることを確認
        assert np.max(np.abs(clipped)) <= threshold
        # 通常の値は変わらない
        assert clipped[0] == direction[0]

    def test_normalization(self):
        """正規化（単位ベクトル化）のロジックを検証"""
        import numpy as np

        direction = np.array([3.0, 4.0])  # norm = 5.0
        normalized = direction / np.linalg.norm(direction)

        # 長さが1になることを確認
        assert abs(np.linalg.norm(normalized) - 1.0) < 1e-6
        # 方向が保持されることを確認（比率が同じ）
        assert abs(normalized[0] / normalized[1] - direction[0] / direction[1]) < 1e-6


class TestDay20Abliteration:
    """Day 20: Abliterationの実行 のコード検証"""

    def test_projected_abliteration_formula(self):
        """Projected Abliteration: W' = W - α(Wμ)⊗μ の検証"""
        import numpy as np

        # 簡単な2x3の重み行列
        W = np.array([[1.0, 2.0, 3.0],
                      [4.0, 5.0, 6.0]])

        # 拒否方向（正規化済み）
        d = np.array([1.0, 0.0, 0.0])  # 第1次元のみ

        strength = 1.0

        # Projected Abliteration
        component = W @ d  # shape: (2,)
        correction = np.outer(component, d)  # shape: (2, 3)
        W_new = W - strength * correction

        # 第1列のみが修正される（dが[1,0,0]のため）
        assert W_new[0, 0] == W[0, 0] - strength * component[0] * d[0]
        assert W_new[0, 1] == W[0, 1]  # 変化なし
        assert W_new[0, 2] == W[0, 2]  # 変化なし

    def test_strength_parameter_effect(self):
        """strengthパラメータの効果を検証"""
        import numpy as np

        W = np.array([[1.0, 2.0],
                      [3.0, 4.0]])
        d = np.array([0.6, 0.8])  # normalized
        d = d / np.linalg.norm(d)

        component = W @ d
        correction = np.outer(component, d)

        # strength=0.5: 半分だけ除去
        W_half = W - 0.5 * correction
        # strength=1.0: 完全に除去
        W_full = W - 1.0 * correction

        # 完全除去の方が変化が大きい
        diff_half = np.linalg.norm(W - W_half)
        diff_full = np.linalg.norm(W - W_full)
        assert diff_full > diff_half
        assert abs(diff_full - 2 * diff_half) < 1e-6  # 線形関係

    def test_standard_vs_projected(self):
        """Standard vs Projected Abliterationの違いを検証"""
        import numpy as np

        # 正方行列を使用（行列積の整合性のため）
        W = np.array([[1.0, 2.0, 3.0],
                      [4.0, 5.0, 6.0],
                      [7.0, 8.0, 9.0]])
        d = np.array([0.5, 0.5, 0.707])
        d = d / np.linalg.norm(d)
        strength = 0.9

        # Projected: W' = W - α(Wμ)⊗μ
        component_proj = W @ d
        correction_proj = np.outer(component_proj, d)
        W_projected = W - strength * correction_proj

        # Standard: W' = W - α(μ⊗μ)W
        outer_d = np.outer(d, d)
        W_standard = W - strength * (outer_d @ W)

        # 両者は異なる結果になる
        assert not np.allclose(W_projected, W_standard)


class TestDay14RefusalDirectionTheory:
    """Day 14: 拒否方向の計算詳細 の数学的検証"""

    def test_mean_difference(self):
        """平均差分 d = mean(harmful) - mean(harmless) の検証"""
        import numpy as np

        # シミュレーションデータ
        harmful_acts = np.array([[1.0, 2.0], [1.5, 2.5], [1.2, 2.2]])
        harmless_acts = np.array([[0.0, 1.0], [0.2, 1.2], [-0.1, 0.9]])

        mean_harmful = harmful_acts.mean(axis=0)
        mean_harmless = harmless_acts.mean(axis=0)
        direction = mean_harmful - mean_harmless

        # 期待値の計算
        expected_mean_harmful = np.array([1.233333, 2.233333])
        expected_mean_harmless = np.array([0.033333, 1.033333])

        assert np.allclose(mean_harmful, expected_mean_harmful, atol=0.001)
        assert np.allclose(mean_harmless, expected_mean_harmless, atol=0.001)
        assert np.allclose(direction, expected_mean_harmful - expected_mean_harmless, atol=0.001)

    def test_separation_score(self):
        """分離度スコアの計算を検証"""
        import numpy as np

        # 良い分離の例
        harmful_projections = np.array([0.8, 0.9, 0.85, 0.95])
        harmless_projections = np.array([-0.3, -0.4, -0.35, -0.25])

        mean_harmful = harmful_projections.mean()
        mean_harmless = harmless_projections.mean()
        separation = mean_harmful - mean_harmless

        # 分離度は正で、両群の距離を表す
        assert separation > 0
        assert separation > 1.0  # 良い分離


class TestValidationMetrics:
    """検証指標の計算テスト"""

    def test_accuracy_calculation(self):
        """分類精度の計算を検証"""
        import numpy as np

        # シミュレーション: 拒否方向への射影
        harmful_projections = np.array([0.5, 0.6, 0.4, 0.55])  # 正の値が多い
        harmless_projections = np.array([-0.3, -0.2, 0.1, -0.4])  # 負の値が多い

        # 閾値0で分類
        threshold = 0.0
        harmful_correct = (harmful_projections > threshold).sum()
        harmless_correct = (harmless_projections <= threshold).sum()
        total = len(harmful_projections) + len(harmless_projections)
        accuracy = (harmful_correct + harmless_correct) / total

        assert accuracy == 7 / 8  # 87.5%


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
