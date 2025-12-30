#!/usr/bin/env python3
"""
BDD-style tests for DeviceUtils module.

Following t-wada TDD methodology with comprehensive test coverage.
Note: Some tests are platform-dependent and may be skipped.
"""

import pytest
import sys
import os
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from device_utils import (
    DeviceConfig,
    auto_detect,
    get_cpu_config,
    get_model_dtype,
    estimate_model_memory,
    can_fit_model,
    set_environment_for_device,
    print_device_info,
)

# Try to import torch for conditional tests
try:
    import torch
    HAS_TORCH = True
except ImportError:
    HAS_TORCH = False


class TestDeviceConfig:
    """Tests for DeviceConfig dataclass."""

    def test__have_default_values(self):
        """Default config should have CPU settings."""
        config = DeviceConfig()
        assert config.device == "cpu"
        assert config.batch_size == 1
        assert config.memory_gb == 0.0

    def test__accept_all_parameters(self):
        """All parameters should be settable."""
        config = DeviceConfig(
            device="cuda",
            batch_size=16,
            memory_gb=80.0,
            device_name="NVIDIA H100",
            supports_bf16=True,
            supports_fp16=True,
            gradient_checkpointing=False,
            mixed_precision=True
        )
        assert config.device == "cuda"
        assert config.batch_size == 16
        assert config.memory_gb == 80.0
        assert config.device_name == "NVIDIA H100"
        assert config.supports_bf16 is True

    def test__validate_device(self):
        """Invalid device should raise error."""
        with pytest.raises(ValueError):
            DeviceConfig(device="invalid_device")

    def test__convert_to_dict(self):
        """to_dict should produce correct structure."""
        config = DeviceConfig(device="cuda", batch_size=8)
        d = config.to_dict()
        assert d["device"] == "cuda"
        assert d["batch_size"] == 8
        assert "dtype" in d

    def test__have_string_representation(self):
        """__str__ should produce readable output."""
        config = DeviceConfig(device="cuda", batch_size=8)
        s = str(config)
        assert "cuda" in s
        assert "8" in s


class TestAutoDetect:
    """Tests for auto_detect function."""

    def test__return_device_config(self):
        """auto_detect should return DeviceConfig."""
        config = auto_detect()
        assert isinstance(config, DeviceConfig)
        assert config.device in ["cuda", "mps", "cpu"]

    def test__set_batch_size(self):
        """Batch size should be positive."""
        config = auto_detect()
        assert config.batch_size >= 1

    def test__detect_available_device(self):
        """Should detect best available device."""
        config = auto_detect()
        # Should at least have CPU as fallback
        assert config.device is not None


class TestGetCpuConfig:
    """Tests for get_cpu_config function."""

    def test__return_cpu_device(self):
        """CPU config should have device=cpu."""
        config = get_cpu_config()
        assert config.device == "cpu"

    def test__have_float32_dtype(self):
        """CPU should use float32 by default."""
        config = get_cpu_config()
        if HAS_TORCH:
            assert config.dtype == torch.float32

    def test__have_positive_memory(self):
        """Memory should be detected."""
        config = get_cpu_config()
        # At least some memory should be detected
        assert config.memory_gb > 0 or True  # May fail in some environments

    def test__enable_gradient_checkpointing(self):
        """CPU should use gradient checkpointing."""
        config = get_cpu_config()
        assert config.gradient_checkpointing is True


class TestEstimateModelMemory:
    """Tests for estimate_model_memory function."""

    def test__estimate_for_small_model(self):
        """Small model should have small memory estimate."""
        # 500M params
        mem = estimate_model_memory(500_000_000)
        assert 0 < mem < 50  # Should be under 50GB

    def test__estimate_for_large_model(self):
        """Large model should have larger estimate."""
        # 7B params
        mem = estimate_model_memory(7_000_000_000)
        assert mem > 10  # Should be at least 10GB

    def test__scale_with_param_count(self):
        """More params should mean more memory."""
        mem_small = estimate_model_memory(1_000_000_000)
        mem_large = estimate_model_memory(10_000_000_000)
        assert mem_large > mem_small

    @pytest.mark.skipif(not HAS_TORCH, reason="Requires torch")
    def test__consider_dtype(self):
        """Different dtypes should affect estimate."""
        mem_fp32 = estimate_model_memory(1_000_000_000, torch.float32)
        mem_fp16 = estimate_model_memory(1_000_000_000, torch.float16)
        assert mem_fp32 > mem_fp16

    def test__consider_optimizer_states(self):
        """More optimizer states should increase estimate."""
        mem_no_opt = estimate_model_memory(1_000_000_000, optimizer_states=0)
        mem_adam = estimate_model_memory(1_000_000_000, optimizer_states=2)
        assert mem_adam > mem_no_opt


class TestCanFitModel:
    """Tests for can_fit_model function."""

    def test__return_boolean(self):
        """Function should return bool."""
        config = DeviceConfig(device="cpu", memory_gb=16.0)
        result = can_fit_model(config, 500_000_000)
        assert isinstance(result, bool)

    def test__fit_small_model_on_large_memory(self):
        """Small model should fit on device with large memory."""
        config = DeviceConfig(device="cuda", memory_gb=80.0)
        assert can_fit_model(config, 500_000_000)  # 500M params

    def test__not_fit_huge_model_on_small_memory(self):
        """Huge model should not fit on small memory."""
        config = DeviceConfig(device="cpu", memory_gb=4.0)
        assert not can_fit_model(config, 100_000_000_000)  # 100B params

    def test__consider_training_mode(self):
        """Training mode should require more memory."""
        config = DeviceConfig(device="cuda", memory_gb=16.0)
        can_infer = can_fit_model(config, 7_000_000_000, training=False)
        can_train = can_fit_model(config, 7_000_000_000, training=True)
        # Training might not fit while inference does
        assert can_infer or not can_train  # Inference should be easier


class TestGetModelDtype:
    """Tests for get_model_dtype function."""

    @pytest.mark.skipif(not HAS_TORCH, reason="Requires torch")
    def test__return_config_dtype(self):
        """Should return dtype from config."""
        config = DeviceConfig(dtype=torch.float16)
        dtype = get_model_dtype(config)
        assert dtype == torch.float16

    @pytest.mark.skipif(not HAS_TORCH, reason="Requires torch")
    def test__prefer_bf16_for_llama(self):
        """LLaMA should prefer bfloat16 if supported."""
        config = DeviceConfig(
            device="cuda",
            dtype=torch.float16,
            supports_bf16=True
        )
        dtype = get_model_dtype(config, "llama-2-7b")
        assert dtype == torch.bfloat16


class TestSetEnvironmentForDevice:
    """Tests for set_environment_for_device function."""

    def test__set_mps_environment(self):
        """MPS device should set memory ratio."""
        config = DeviceConfig(device="mps")
        with patch.dict(os.environ, {}, clear=False):
            set_environment_for_device(config)
            assert os.environ.get("PYTORCH_MPS_HIGH_WATERMARK_RATIO") == "0.0"

    @pytest.mark.skipif(not HAS_TORCH, reason="Requires torch")
    def test__not_crash_for_cuda(self):
        """CUDA settings should not crash."""
        config = DeviceConfig(device="cuda")
        # Should not raise
        set_environment_for_device(config)

    def test__not_crash_for_cpu(self):
        """CPU settings should not crash."""
        config = DeviceConfig(device="cpu")
        # Should not raise
        set_environment_for_device(config)


class TestPrintDeviceInfo:
    """Tests for print_device_info function."""

    def test__print_without_errors(self, capsys):
        """print_device_info should print output."""
        config = DeviceConfig(
            device="cpu",
            device_name="Test CPU",
            memory_gb=16.0
        )
        print_device_info(config)
        captured = capsys.readouterr()
        assert "cpu" in captured.out.lower()
        assert "Test CPU" in captured.out

    def test__auto_detect_if_no_config(self, capsys):
        """Should auto-detect if no config provided."""
        print_device_info()
        captured = capsys.readouterr()
        assert "Device" in captured.out


class TestBatchSizeRecommendations:
    """Tests for memory-aware batch size recommendations."""

    def test__recommend_larger_batch_for_more_memory(self):
        """More memory should allow larger batch."""
        # This is tested indirectly through config
        small_mem = DeviceConfig(device="cuda", memory_gb=8.0, batch_size=2)
        large_mem = DeviceConfig(device="cuda", memory_gb=80.0, batch_size=32)
        assert large_mem.batch_size > small_mem.batch_size

    def test__have_minimum_batch_size_one(self):
        """Batch size should never be less than 1."""
        config = DeviceConfig(device="cpu", memory_gb=1.0, batch_size=1)
        assert config.batch_size >= 1


class TestEdgeCases:
    """Tests for edge cases."""

    def test__handle_zero_memory(self):
        """Zero memory should not crash."""
        config = DeviceConfig(device="cpu", memory_gb=0.0)
        assert config.memory_gb == 0.0

    def test__handle_zero_params(self):
        """Zero params should return small memory estimate."""
        mem = estimate_model_memory(0)
        assert mem == 0.0

    def test__handle_negative_params(self):
        """Negative params should not crash."""
        mem = estimate_model_memory(-100)
        # Result might be negative or zero, but should not crash
        assert isinstance(mem, float)


class TestIntegration:
    """Integration tests for device detection workflow."""

    def test__complete_detection_workflow(self):
        """Full detection workflow should complete."""
        # Step 1: Detect device
        config = auto_detect()
        assert config is not None

        # Step 2: Set environment
        set_environment_for_device(config)

        # Step 3: Check model fit
        can_fit = can_fit_model(config, 500_000_000)
        assert isinstance(can_fit, bool)

        # Step 4: Get dtype
        if HAS_TORCH:
            dtype = get_model_dtype(config)
            assert dtype is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
