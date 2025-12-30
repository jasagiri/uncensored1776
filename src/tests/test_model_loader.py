#!/usr/bin/env python3
"""
モデルローダーモジュールのユニットテスト
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
import torch

from model_loader import ModelLoader


class TestModelLoaderInit:
    """ModelLoaderの初期化テスト"""

    def test__default_device_is_auto(self):
        """デフォルトデバイスがautoであること"""
        loader = ModelLoader()
        assert loader.default_device == "auto"

    def test__custom_device(self):
        """カスタムデバイスを指定できること"""
        loader = ModelLoader(default_device="cpu")
        assert loader.default_device == "cpu"


class TestModelLoaderGetOptimalDevice:
    """get_optimal_deviceの静的メソッドテスト"""

    @patch('model_loader.torch.cuda.is_available', return_value=True)
    def test__return_cuda_when_available(self, mock_cuda):
        """CUDAが利用可能な場合cudaを返す"""
        assert ModelLoader.get_optimal_device() == "cuda"

    @patch('model_loader.torch.cuda.is_available', return_value=False)
    @patch('model_loader.torch.backends.mps.is_available', return_value=True)
    def test__return_mps_when_available(self, mock_mps, mock_cuda):
        """MPSが利用可能な場合mpsを返す"""
        assert ModelLoader.get_optimal_device() == "mps"

    @patch('model_loader.torch.cuda.is_available', return_value=False)
    @patch('model_loader.torch.backends.mps.is_available', return_value=False)
    def test__return_cpu_when_no_gpu(self, mock_mps, mock_cuda):
        """GPUが利用不可の場合cpuを返す"""
        assert ModelLoader.get_optimal_device() == "cpu"


class TestModelLoaderGetDeviceInfo:
    """get_device_infoの静的メソッドテスト"""

    @patch('model_loader.torch.cuda.is_available', return_value=False)
    @patch('model_loader.torch.backends.mps.is_available', return_value=False)
    def test__return_device_info_dict(self, mock_mps, mock_cuda):
        """デバイス情報辞書を返す"""
        info = ModelLoader.get_device_info()
        assert isinstance(info, dict)
        assert "cuda_available" in info
        assert "mps_available" in info
        assert "optimal_device" in info

    @patch('model_loader.torch.cuda.is_available', return_value=True)
    @patch('model_loader.torch.cuda.device_count', return_value=2)
    @patch('model_loader.torch.cuda.get_device_name', return_value="NVIDIA GeForce RTX 3090")
    @patch('model_loader.torch.backends.mps.is_available', return_value=False)
    def test__include_cuda_details_when_available(self, mock_mps, mock_name, mock_count, mock_cuda):
        """CUDA利用可能時に詳細情報を含む"""
        info = ModelLoader.get_device_info()
        assert info["cuda_available"] is True
        assert info["cuda_device_count"] == 2
        assert "NVIDIA" in info["cuda_device_name"]


class TestModelLoaderLoad:
    """loadメソッドのテスト"""

    @patch('model_loader.AutoTokenizer.from_pretrained')
    @patch('model_loader.AutoModelForCausalLM.from_pretrained')
    def test__load_model_and_tokenizer(self, mock_model, mock_tokenizer):
        """モデルとトークナイザーをロードする"""
        # Mock setup
        mock_model_instance = Mock()
        mock_model_instance.config.num_hidden_layers = 24
        mock_model.return_value = mock_model_instance

        mock_tokenizer_instance = Mock()
        mock_tokenizer.return_value = mock_tokenizer_instance

        loader = ModelLoader(default_device="cpu")
        model, tokenizer = loader.load("test-model")

        mock_tokenizer.assert_called_once()
        mock_model.assert_called_once()
        mock_model_instance.eval.assert_called_once()

    @patch('model_loader.AutoTokenizer.from_pretrained')
    @patch('model_loader.AutoModelForCausalLM.from_pretrained')
    def test__use_default_device(self, mock_model, mock_tokenizer):
        """デフォルトデバイスを使用する"""
        mock_model_instance = Mock()
        mock_model_instance.config.num_hidden_layers = 24
        mock_model.return_value = mock_model_instance
        mock_tokenizer.return_value = Mock()

        loader = ModelLoader(default_device="cpu")
        loader.load("test-model")

        call_kwargs = mock_model.call_args[1]
        assert call_kwargs["device_map"] == "cpu"

    @patch('model_loader.AutoTokenizer.from_pretrained')
    @patch('model_loader.AutoModelForCausalLM.from_pretrained')
    def test__override_device(self, mock_model, mock_tokenizer):
        """デバイスをオーバーライドできる"""
        mock_model_instance = Mock()
        mock_model_instance.config.num_hidden_layers = 24
        mock_model.return_value = mock_model_instance
        mock_tokenizer.return_value = Mock()

        loader = ModelLoader(default_device="auto")
        loader.load("test-model", device="cpu")

        call_kwargs = mock_model.call_args[1]
        assert call_kwargs["device_map"] == "cpu"

    @patch('model_loader.AutoTokenizer.from_pretrained')
    @patch('model_loader.AutoModelForCausalLM.from_pretrained')
    def test__use_specified_dtype(self, mock_model, mock_tokenizer):
        """指定されたdtypeを使用する"""
        mock_model_instance = Mock()
        mock_model_instance.config.num_hidden_layers = 24
        mock_model.return_value = mock_model_instance
        mock_tokenizer.return_value = Mock()

        loader = ModelLoader()
        loader.load("test-model", dtype=torch.bfloat16)

        call_kwargs = mock_model.call_args[1]
        assert call_kwargs["torch_dtype"] == torch.bfloat16


class TestModelLoaderLoadForAbliteration:
    """load_for_abliterationメソッドのテスト"""

    @patch('model_loader.AutoTokenizer.from_pretrained')
    @patch('model_loader.AutoModelForCausalLM.from_pretrained')
    def test__disable_gradients(self, mock_model, mock_tokenizer):
        """勾配を無効化する"""
        mock_param = Mock()
        mock_model_instance = Mock()
        mock_model_instance.config.num_hidden_layers = 24
        mock_model_instance.parameters.return_value = [mock_param]
        mock_model.return_value = mock_model_instance
        mock_tokenizer.return_value = Mock()

        loader = ModelLoader(default_device="cpu")
        model, tokenizer = loader.load_for_abliteration("test-model")

        # requires_gradがFalseに設定されていることを確認
        assert mock_param.requires_grad is False

    @patch('model_loader.AutoTokenizer.from_pretrained')
    @patch('model_loader.AutoModelForCausalLM.from_pretrained')
    def test__return_model_and_tokenizer(self, mock_model, mock_tokenizer):
        """モデルとトークナイザーを返す"""
        mock_model_instance = Mock()
        mock_model_instance.config.num_hidden_layers = 24
        mock_model_instance.parameters.return_value = []
        mock_model.return_value = mock_model_instance
        mock_tokenizer.return_value = Mock()

        loader = ModelLoader(default_device="cpu")
        model, tokenizer = loader.load_for_abliteration("test-model")

        assert model is mock_model_instance
        assert tokenizer is not None


class TestModelLoaderEdgeCases:
    """エッジケースのテスト"""

    @patch('model_loader.AutoTokenizer.from_pretrained')
    @patch('model_loader.AutoModelForCausalLM.from_pretrained')
    def test__trust_remote_code_default(self, mock_model, mock_tokenizer):
        """trust_remote_codeのデフォルト値はTrue"""
        mock_model_instance = Mock()
        mock_model_instance.config.num_hidden_layers = 24
        mock_model.return_value = mock_model_instance
        mock_tokenizer.return_value = Mock()

        loader = ModelLoader(default_device="cpu")
        loader.load("test-model")

        call_kwargs = mock_tokenizer.call_args[1]
        assert call_kwargs["trust_remote_code"] is True

    @patch('model_loader.AutoTokenizer.from_pretrained')
    @patch('model_loader.AutoModelForCausalLM.from_pretrained')
    def test__trust_remote_code_can_be_disabled(self, mock_model, mock_tokenizer):
        """trust_remote_codeを無効にできる"""
        mock_model_instance = Mock()
        mock_model_instance.config.num_hidden_layers = 24
        mock_model.return_value = mock_model_instance
        mock_tokenizer.return_value = Mock()

        loader = ModelLoader(default_device="cpu")
        loader.load("test-model", trust_remote_code=False)

        call_kwargs = mock_tokenizer.call_args[1]
        assert call_kwargs["trust_remote_code"] is False
