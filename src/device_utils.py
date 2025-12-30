#!/usr/bin/env python3
"""
Device Utilities Module - Cross-platform device detection and configuration.

This module provides unified device management for training and inference
across CUDA, MPS (Apple Silicon), and CPU backends.

Usage:
    from device_utils import DeviceConfig, auto_detect

    config = auto_detect()
    model = model.to(config.device)
    print(f"Using {config.device} with batch size {config.batch_size}")

References:
    - PyTorch Device Management
    - Apple Metal Performance Shaders
"""

import os
import sys
import torch
from dataclasses import dataclass, field
from typing import Optional, Dict, Any


@dataclass
class DeviceConfig:
    """Configuration for device and compute settings.

    Attributes:
        device: Target device string (cuda, mps, cpu).
        dtype: Data type for computation.
        batch_size: Recommended batch size for this device.
        memory_gb: Available memory in gigabytes.
        device_name: Human-readable device name.
        supports_bf16: Whether bfloat16 is supported.
        supports_fp16: Whether float16 is supported.
        gradient_checkpointing: Whether to use gradient checkpointing.
        mixed_precision: Whether to use mixed precision training.
    """
    device: str = "cpu"
    dtype: torch.dtype = torch.float32
    batch_size: int = 1
    memory_gb: float = 0.0
    device_name: str = "CPU"
    supports_bf16: bool = False
    supports_fp16: bool = False
    gradient_checkpointing: bool = False
    mixed_precision: bool = False

    def __post_init__(self):
        """Validate configuration after initialization."""
        valid_devices = ["cuda", "mps", "cpu"]
        if self.device not in valid_devices:
            raise ValueError(f"Invalid device: {self.device}. Must be one of {valid_devices}")

    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary."""
        return {
            "device": self.device,
            "dtype": str(self.dtype),
            "batch_size": self.batch_size,
            "memory_gb": self.memory_gb,
            "device_name": self.device_name,
            "supports_bf16": self.supports_bf16,
            "supports_fp16": self.supports_fp16,
            "gradient_checkpointing": self.gradient_checkpointing,
            "mixed_precision": self.mixed_precision
        }

    def __str__(self) -> str:
        """Human-readable string representation."""
        return (
            f"DeviceConfig(\n"
            f"  device={self.device},\n"
            f"  dtype={self.dtype},\n"
            f"  batch_size={self.batch_size},\n"
            f"  memory_gb={self.memory_gb:.1f},\n"
            f"  device_name={self.device_name}\n"
            f")"
        )


def get_cuda_config() -> DeviceConfig:
    """Get configuration for CUDA devices.

    Returns:
        DeviceConfig optimized for CUDA.
    """
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is not available")

    device_idx = torch.cuda.current_device()
    device_name = torch.cuda.get_device_name(device_idx)
    memory_gb = torch.cuda.get_device_properties(device_idx).total_memory / (1024**3)

    # Determine optimal dtype
    supports_bf16 = torch.cuda.is_bf16_supported()
    supports_fp16 = True  # All CUDA GPUs support FP16

    if supports_bf16:
        dtype = torch.bfloat16
    else:
        dtype = torch.float16

    # Memory-aware batch size recommendations
    if memory_gb >= 80:  # H100, A100 80GB
        batch_size = 32
        gradient_checkpointing = False
    elif memory_gb >= 40:  # A100 40GB, A6000
        batch_size = 16
        gradient_checkpointing = False
    elif memory_gb >= 24:  # RTX 4090, A5000
        batch_size = 8
        gradient_checkpointing = False
    elif memory_gb >= 16:  # RTX 4080, V100
        batch_size = 4
        gradient_checkpointing = True
    elif memory_gb >= 8:  # RTX 3070, RTX 4060
        batch_size = 2
        gradient_checkpointing = True
    else:  # Low memory GPUs
        batch_size = 1
        gradient_checkpointing = True

    return DeviceConfig(
        device="cuda",
        dtype=dtype,
        batch_size=batch_size,
        memory_gb=memory_gb,
        device_name=device_name,
        supports_bf16=supports_bf16,
        supports_fp16=supports_fp16,
        gradient_checkpointing=gradient_checkpointing,
        mixed_precision=True
    )


def get_mps_config() -> DeviceConfig:
    """Get configuration for MPS (Apple Silicon) devices.

    Returns:
        DeviceConfig optimized for MPS.
    """
    if not torch.backends.mps.is_available():
        raise RuntimeError("MPS is not available")

    # Get system memory (unified memory architecture)
    try:
        import subprocess
        result = subprocess.run(
            ["sysctl", "-n", "hw.memsize"],
            capture_output=True,
            text=True
        )
        memory_bytes = int(result.stdout.strip())
        memory_gb = memory_bytes / (1024**3)
    except Exception:
        memory_gb = 8.0  # Default fallback

    # Determine chip name
    try:
        result = subprocess.run(
            ["sysctl", "-n", "machdep.cpu.brand_string"],
            capture_output=True,
            text=True
        )
        device_name = result.stdout.strip()
        if "Apple" not in device_name:
            device_name = "Apple Silicon"
    except Exception:
        device_name = "Apple Silicon"

    # MPS only supports float16, not bfloat16
    dtype = torch.float16
    supports_bf16 = False
    supports_fp16 = True

    # Memory-aware batch size for unified memory
    # Note: MPS shares memory with system, so be conservative
    if memory_gb >= 128:  # Mac Studio Ultra
        batch_size = 16
        gradient_checkpointing = False
    elif memory_gb >= 64:  # Mac Studio Max
        batch_size = 8
        gradient_checkpointing = False
    elif memory_gb >= 32:  # MacBook Pro Max
        batch_size = 4
        gradient_checkpointing = True
    elif memory_gb >= 16:  # MacBook Pro
        batch_size = 2
        gradient_checkpointing = True
    else:  # MacBook Air / base models
        batch_size = 1
        gradient_checkpointing = True

    return DeviceConfig(
        device="mps",
        dtype=dtype,
        batch_size=batch_size,
        memory_gb=memory_gb,
        device_name=device_name,
        supports_bf16=supports_bf16,
        supports_fp16=supports_fp16,
        gradient_checkpointing=gradient_checkpointing,
        mixed_precision=True
    )


def get_cpu_config() -> DeviceConfig:
    """Get configuration for CPU devices.

    Returns:
        DeviceConfig optimized for CPU.
    """
    try:
        import psutil
        memory_gb = psutil.virtual_memory().total / (1024**3)
    except ImportError:
        # Fallback without psutil
        memory_gb = 8.0

    # Get CPU name
    try:
        import platform
        device_name = platform.processor() or "CPU"
    except Exception:
        device_name = "CPU"

    # CPU uses float32 for best compatibility
    dtype = torch.float32

    # Memory-aware batch size
    if memory_gb >= 128:
        batch_size = 8
    elif memory_gb >= 64:
        batch_size = 4
    elif memory_gb >= 32:
        batch_size = 2
    else:
        batch_size = 1

    return DeviceConfig(
        device="cpu",
        dtype=dtype,
        batch_size=batch_size,
        memory_gb=memory_gb,
        device_name=device_name,
        supports_bf16=False,
        supports_fp16=False,
        gradient_checkpointing=True,
        mixed_precision=False
    )


def auto_detect() -> DeviceConfig:
    """Automatically detect and configure the optimal device.

    Priority: CUDA > MPS > CPU

    Returns:
        DeviceConfig for the best available device.

    Example:
        >>> config = auto_detect()
        >>> print(f"Using {config.device}")
        Using cuda
    """
    # Check CUDA first
    if torch.cuda.is_available():
        try:
            return get_cuda_config()
        except Exception as e:
            print(f"Warning: CUDA available but config failed: {e}")

    # Check MPS (Apple Silicon)
    if torch.backends.mps.is_available():
        try:
            return get_mps_config()
        except Exception as e:
            print(f"Warning: MPS available but config failed: {e}")

    # Fallback to CPU
    return get_cpu_config()


def set_environment_for_device(config: DeviceConfig):
    """Set environment variables optimized for the device.

    Args:
        config: Device configuration to optimize for.
    """
    if config.device == "mps":
        # Suppress MPS memory warnings
        os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"

    elif config.device == "cuda":
        # Enable TF32 for Ampere+ GPUs
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True

        # Enable cudnn benchmark for consistent input sizes
        torch.backends.cudnn.benchmark = True

    elif config.device == "cpu":
        # Set number of threads for CPU
        num_threads = os.cpu_count() or 4
        torch.set_num_threads(num_threads)


def get_model_dtype(config: DeviceConfig, model_name: str = "") -> torch.dtype:
    """Get the appropriate dtype for loading a model.

    Args:
        config: Device configuration.
        model_name: Optional model name for model-specific handling.

    Returns:
        Appropriate torch dtype.
    """
    # Some models have specific dtype requirements
    if "llama" in model_name.lower() and config.supports_bf16:
        return torch.bfloat16

    return config.dtype


def estimate_model_memory(
    num_params: int,
    dtype: torch.dtype = torch.float16,
    optimizer_states: int = 2  # Adam has 2 states
) -> float:
    """Estimate memory requirements for a model.

    Args:
        num_params: Number of model parameters.
        dtype: Data type for parameters.
        optimizer_states: Number of optimizer state tensors.

    Returns:
        Estimated memory in GB.
    """
    bytes_per_param = {
        torch.float32: 4,
        torch.float16: 2,
        torch.bfloat16: 2,
        torch.int8: 1,
    }

    param_bytes = bytes_per_param.get(dtype, 4)
    model_memory = num_params * param_bytes

    # Training requires gradients and optimizer states
    training_memory = model_memory * (1 + 1 + optimizer_states)  # params + grads + optimizer

    # Add ~20% overhead for activations and buffers
    total_memory = training_memory * 1.2

    return total_memory / (1024**3)


def can_fit_model(
    config: DeviceConfig,
    num_params: int,
    training: bool = True
) -> bool:
    """Check if a model can fit on the device.

    Args:
        config: Device configuration.
        num_params: Number of model parameters.
        training: Whether model will be trained (requires more memory).

    Returns:
        True if model can fit.
    """
    required = estimate_model_memory(
        num_params,
        config.dtype,
        optimizer_states=2 if training else 0
    )

    # Leave some headroom (80% of available memory)
    available = config.memory_gb * 0.8

    return required <= available


def print_device_info(config: Optional[DeviceConfig] = None):
    """Print device information to console.

    Args:
        config: Optional config to display. If None, auto-detects.
    """
    if config is None:
        config = auto_detect()

    print("=" * 50)
    print("Device Configuration")
    print("=" * 50)
    print(f"Device:       {config.device}")
    print(f"Device Name:  {config.device_name}")
    print(f"Memory:       {config.memory_gb:.1f} GB")
    print(f"Data Type:    {config.dtype}")
    print(f"Batch Size:   {config.batch_size}")
    print(f"BF16 Support: {config.supports_bf16}")
    print(f"FP16 Support: {config.supports_fp16}")
    print(f"Grad Ckpt:    {config.gradient_checkpointing}")
    print(f"Mixed Prec:   {config.mixed_precision}")
    print("=" * 50)


if __name__ == "__main__":
    # Auto-detect and display device info
    print("Auto-detecting device configuration...\n")
    config = auto_detect()
    print_device_info(config)

    # Set environment
    set_environment_for_device(config)
    print("\nEnvironment variables set for optimal performance.")

    # Example model size check
    model_sizes = {
        "0.5B": 500_000_000,
        "1.5B": 1_500_000_000,
        "7B": 7_000_000_000,
        "13B": 13_000_000_000,
    }

    print("\nModel fit analysis (training mode):")
    for name, params in model_sizes.items():
        can_fit = can_fit_model(config, params, training=True)
        required = estimate_model_memory(params, config.dtype)
        status = "✓" if can_fit else "✗"
        print(f"  {status} {name:5s} - requires ~{required:.1f} GB")
