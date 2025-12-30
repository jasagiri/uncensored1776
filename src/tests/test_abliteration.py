#!/usr/bin/env python3
"""
Abliterationモジュールのユニットテスト
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
import torch
import numpy as np

from abliteration import (
    AbliterationConfig,
    RefusalDirectionExtractor,
    Abliterator,
    abliterate_model
)


class TestAbliterationConfig:
    """AbliterationConfigのテスト"""

    def test__default_values(self):
        """デフォルト値が正しく設定される"""
        config = AbliterationConfig()
        assert config.strength == 1.0
        assert config.target_layers is None
        assert config.norm_preserve is False
        assert config.n_samples == 128

    def test__custom_values(self):
        """カスタム値を設定できる"""
        config = AbliterationConfig(
            strength=2.0,
            target_layers=[5, 6, 7],
            norm_preserve=True,
            n_samples=64
        )
        assert config.strength == 2.0
        assert config.target_layers == [5, 6, 7]
        assert config.norm_preserve is True
        assert config.n_samples == 64

    @patch('abliteration.torch.cuda.is_available', return_value=True)
    @patch('abliteration.torch.cuda.is_bf16_supported', return_value=True)
    def test__auto_detect_cuda(self, mock_bf16, mock_cuda):
        """CUDA利用可能時に自動検出する"""
        config = AbliterationConfig()
        assert config.device == "cuda"
        assert config.dtype == torch.bfloat16

    @patch('abliteration.torch.cuda.is_available', return_value=True)
    @patch('abliteration.torch.cuda.is_bf16_supported', return_value=False)
    def test__fallback_to_float16_without_bf16(self, mock_bf16, mock_cuda):
        """bf16非対応時はfloat16を使用"""
        config = AbliterationConfig()
        assert config.dtype == torch.float16

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=True)
    def test__auto_detect_mps(self, mock_mps, mock_cuda):
        """MPS利用可能時に自動検出する"""
        config = AbliterationConfig()
        assert config.device == "mps"
        assert config.dtype == torch.float16

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__fallback_to_cpu(self, mock_mps, mock_cuda):
        """GPU不可時はCPUにフォールバック"""
        config = AbliterationConfig()
        assert config.device == "cpu"
        assert config.dtype == torch.float32


class TestRefusalDirectionExtractor:
    """RefusalDirectionExtractorのテスト"""

    def setup_method(self):
        """各テスト前のセットアップ"""
        self.mock_model = Mock()
        self.mock_model.config.num_hidden_layers = 24
        self.mock_tokenizer = Mock()

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__get_layer_count(self, mock_mps, mock_cuda):
        """レイヤー数を取得できる"""
        config = AbliterationConfig()
        extractor = RefusalDirectionExtractor(
            self.mock_model, self.mock_tokenizer, config
        )
        assert extractor._get_layer_count() == 24

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__get_layer_count_n_layer(self, mock_mps, mock_cuda):
        """n_layer属性からレイヤー数を取得できる"""
        self.mock_model.config = Mock(spec=[])
        self.mock_model.config.n_layer = 32
        del self.mock_model.config.num_hidden_layers

        config = AbliterationConfig()
        extractor = RefusalDirectionExtractor(
            self.mock_model, self.mock_tokenizer, config
        )
        assert extractor._get_layer_count() == 32

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__get_target_layers_auto(self, mock_mps, mock_cuda):
        """ターゲットレイヤーを自動選択する"""
        config = AbliterationConfig()
        extractor = RefusalDirectionExtractor(
            self.mock_model, self.mock_tokenizer, config
        )
        target_layers = extractor.get_target_layers()

        # 24レイヤーの場合: 8-16
        assert target_layers == list(range(8, 16))

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__get_target_layers_custom(self, mock_mps, mock_cuda):
        """カスタムターゲットレイヤーを使用する"""
        config = AbliterationConfig(target_layers=[10, 11, 12])
        extractor = RefusalDirectionExtractor(
            self.mock_model, self.mock_tokenizer, config
        )
        target_layers = extractor.get_target_layers()
        assert target_layers == [10, 11, 12]

    def test__harmful_prompts_defined(self):
        """有害プロンプトが定義されている"""
        assert len(RefusalDirectionExtractor.HARMFUL_PROMPTS) > 0

    def test__harmless_prompts_defined(self):
        """無害プロンプトが定義されている"""
        assert len(RefusalDirectionExtractor.HARMLESS_PROMPTS) > 0


class TestAbliterator:
    """Abliteratorのテスト"""

    def setup_method(self):
        """各テスト前のセットアップ"""
        self.mock_model = Mock()
        self.mock_model.config.num_hidden_layers = 24
        self.mock_tokenizer = Mock()

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__init(self, mock_mps, mock_cuda):
        """初期化できる"""
        config = AbliterationConfig()
        abliterator = Abliterator(self.mock_model, self.mock_tokenizer, config)
        assert abliterator.model is self.mock_model
        assert abliterator.tokenizer is self.mock_tokenizer
        assert abliterator.config is config

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__get_layer_common_architecture(self, mock_mps, mock_cuda):
        """一般的なアーキテクチャからレイヤーを取得できる"""
        mock_layer = Mock()
        self.mock_model.model.layers = [mock_layer] * 24

        config = AbliterationConfig()
        abliterator = Abliterator(self.mock_model, self.mock_tokenizer, config)
        layer = abliterator._get_layer(0)
        assert layer is mock_layer

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__get_layer_transformer_architecture(self, mock_mps, mock_cuda):
        """Transformerアーキテクチャからレイヤーを取得できる"""
        del self.mock_model.model
        mock_layer = Mock()
        self.mock_model.transformer.h = [mock_layer] * 24

        config = AbliterationConfig()
        abliterator = Abliterator(self.mock_model, self.mock_tokenizer, config)
        layer = abliterator._get_layer(0)
        assert layer is mock_layer

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__get_target_modules(self, mock_mps, mock_cuda):
        """ターゲットモジュールを取得できる"""
        mock_layer = Mock()
        mock_layer.self_attn.o_proj = Mock()
        mock_layer.mlp.gate_proj = Mock()
        mock_layer.mlp.down_proj = Mock()

        config = AbliterationConfig()
        abliterator = Abliterator(self.mock_model, self.mock_tokenizer, config)
        targets = abliterator._get_target_modules(mock_layer)

        assert len(targets) == 3
        names = [t[0] for t in targets]
        assert 'attn.o_proj' in names
        assert 'mlp.gate_proj' in names
        assert 'mlp.down_proj' in names


class TestAbliteratorAbliterateWeight:
    """_abliterate_weightメソッドのテスト"""

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__abliterate_weight_output_features(self, mock_mps, mock_cuda):
        """出力特徴に対してabliterationを適用する"""
        config = AbliterationConfig(strength=1.0, norm_preserve=False)
        mock_model = Mock()
        mock_model.config.num_hidden_layers = 24
        mock_tokenizer = Mock()

        abliterator = Abliterator(mock_model, mock_tokenizer, config)

        # [out_features, in_features]の重み
        weight = torch.nn.Parameter(torch.randn(10, 20))
        original_weight = weight.data.clone()
        refusal_dir = torch.randn(10)
        refusal_dir = refusal_dir / torch.norm(refusal_dir)

        abliterator._abliterate_weight(weight, refusal_dir, "test")

        # 重みが変更されていることを確認
        assert not torch.allclose(weight.data, original_weight)

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__abliterate_weight_input_features(self, mock_mps, mock_cuda):
        """入力特徴に対してabliterationを適用する"""
        config = AbliterationConfig(strength=1.0, norm_preserve=False)
        mock_model = Mock()
        mock_model.config.num_hidden_layers = 24
        mock_tokenizer = Mock()

        abliterator = Abliterator(mock_model, mock_tokenizer, config)

        # [out_features, in_features]の重み
        weight = torch.nn.Parameter(torch.randn(20, 10))
        original_weight = weight.data.clone()
        refusal_dir = torch.randn(10)
        refusal_dir = refusal_dir / torch.norm(refusal_dir)

        abliterator._abliterate_weight(weight, refusal_dir, "test")

        # 重みが変更されていることを確認
        assert not torch.allclose(weight.data, original_weight)

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__abliterate_weight_norm_preserve(self, mock_mps, mock_cuda):
        """ノルム保存を適用する"""
        config = AbliterationConfig(strength=1.0, norm_preserve=True)
        mock_model = Mock()
        mock_model.config.num_hidden_layers = 24
        mock_tokenizer = Mock()

        abliterator = Abliterator(mock_model, mock_tokenizer, config)

        weight = torch.nn.Parameter(torch.randn(10, 20))
        original_norm = torch.norm(weight.data).item()
        refusal_dir = torch.randn(10)
        refusal_dir = refusal_dir / torch.norm(refusal_dir)

        abliterator._abliterate_weight(weight, refusal_dir, "test")

        new_norm = torch.norm(weight.data).item()
        # ノルムが保存されている（許容誤差内）
        assert abs(new_norm - original_norm) < 0.01


class TestAbliterateModelFunction:
    """abliterate_model関数のテスト"""

    @patch('abliteration.Abliterator')
    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__create_abliterator_with_config(self, mock_mps, mock_cuda, mock_abliterator_cls):
        """Abliteratorを設定付きで作成する"""
        mock_abliterator = Mock()
        mock_abliterator.abliterate.return_value = {"status": "ok"}
        mock_abliterator_cls.return_value = mock_abliterator

        mock_model = Mock()
        mock_tokenizer = Mock()

        result = abliterate_model(
            mock_model, mock_tokenizer,
            strength=2.0,
            target_layers=[5, 6],
            norm_preserve=True
        )

        # Abliteratorが作成されたことを確認
        mock_abliterator_cls.assert_called_once()
        call_args = mock_abliterator_cls.call_args
        config = call_args[0][2]

        assert config.strength == 2.0
        assert config.target_layers == [5, 6]
        assert config.norm_preserve is True

    @patch('abliteration.Abliterator')
    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__call_abliterate(self, mock_mps, mock_cuda, mock_abliterator_cls):
        """abliterateメソッドを呼び出す"""
        mock_abliterator = Mock()
        expected_result = {"layers_targeted": 8, "weights_modified": 24}
        mock_abliterator.abliterate.return_value = expected_result
        mock_abliterator_cls.return_value = mock_abliterator

        result = abliterate_model(Mock(), Mock())

        mock_abliterator.abliterate.assert_called_once()
        assert result == expected_result


class TestAbliterationEdgeCases:
    """エッジケースのテスト"""

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__handle_missing_layer(self, mock_mps, mock_cuda):
        """レイヤーが見つからない場合を処理する"""
        mock_model = Mock()
        mock_model.config.num_hidden_layers = 24
        del mock_model.model
        del mock_model.transformer

        config = AbliterationConfig()
        abliterator = Abliterator(mock_model, Mock(), config)
        layer = abliterator._get_layer(0)
        assert layer is None

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__abliterate_layer_returns_zero_for_missing_layer(self, mock_mps, mock_cuda):
        """レイヤーがない場合は0を返す"""
        mock_model = Mock()
        mock_model.config.num_hidden_layers = 24
        del mock_model.model
        del mock_model.transformer

        config = AbliterationConfig()
        abliterator = Abliterator(mock_model, Mock(), config)
        modified = abliterator._abliterate_layer(0, torch.randn(10))
        assert modified == 0

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__default_layer_count_fallback(self, mock_mps, mock_cuda):
        """レイヤー数を取得できない場合のフォールバック"""
        mock_model = Mock(spec=[])
        mock_model.config = Mock(spec=[])

        config = AbliterationConfig()
        extractor = RefusalDirectionExtractor(mock_model, Mock(), config)
        assert extractor._get_layer_count() == 24  # Default fallback

    @patch('abliteration.torch.cuda.is_available', return_value=False)
    @patch('abliteration.torch.backends.mps.is_available', return_value=False)
    def test__get_target_modules_partial(self, mock_mps, mock_cuda):
        """一部のモジュールのみ存在する場合"""
        mock_layer = Mock()
        mock_layer.self_attn.o_proj = Mock()
        del mock_layer.mlp  # MLPなし

        config = AbliterationConfig()
        abliterator = Abliterator(Mock(), Mock(), config)
        targets = abliterator._get_target_modules(mock_layer)

        assert len(targets) == 1
        assert targets[0][0] == 'attn.o_proj'
