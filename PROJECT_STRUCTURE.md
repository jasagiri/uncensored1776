# Uncensored1776 Project Structure

This document describes the project structure for the Uncensored1776 toolkit.

## Overview

Uncensored1776 is a Python-based toolkit for LLM censorship detection and removal.

## Directory Structure

```
uncensored1776/
├── src/                         # Python Source Code
│   ├── censorship_detector.py   # Core censorship detection module
│   ├── test_model_censorship.py # Model censorship testing
│   ├── train_mac.py             # Mac/CUDA training script
│   ├── abliteration.py          # Abliteration implementation
│   ├── aggressive_decensor.py   # Aggressive decensoring pipeline
│   ├── aggressive_decensor_round2.py  # Multi-stage pipeline
│   ├── decensor_pipeline.py     # Complete decensoring pipeline
│   ├── convert_to_ollama.py     # Ollama format conversion
│   ├── measure_refusals.py      # Refusal direction measurement
│   ├── analyze_refusals.py      # Refusal analysis & visualization
│   ├── tests/                   # Python Tests (BDD style)
│   │   ├── test_censorship_detector_bdd.py
│   │   └── test_censorship_detector_coverage.py
│   └── data_generation/         # Data Generation Scripts
│       ├── topics/              # Topic definitions by category
│       ├── comprehensive_topics.py
│       └── ...
│
├── data/                        # Training Data (for reproducibility)
│   ├── high_quality/            # High Quality Training Dataset
│   │   ├── final/               # Final train/val splits
│   │   ├── training/            # Training data
│   │   └── raw_facts/           # Raw factual data
│   └── topics/                  # Topic Definitions (79+ countries)
│       ├── high_high.json       # High censorship × High sensitivity
│       ├── china_political.json
│       ├── russia_ukraine.json
│       └── ...
│
├── configs/                     # Configuration Files
│   └── ...
│
├── results/                     # Test Results (JSON reports)
│   └── ...
│
├── docs/                        # Documentation
│   ├── api_reference.md
│   ├── installation.md
│   ├── examples.md
│   └── mac_studio_guide.md
│
├── outputs/                     # Model Outputs (not in git)
│   └── ...                      # See .gitignore
│
├── .gitignore                   # Git exclusions
├── pyproject.toml               # Python Package Config
├── requirements.txt             # Python Dependencies
├── Makefile                     # Build System
├── README.md                    # Main Documentation
├── CHANGELOG.md                 # Version History
├── LICENSE                      # Apache-2.0 License
└── PROJECT_STRUCTURE.md         # This File
```

## Key Changes (v0.1.0)

### Simplified to Python-Only
- **Renamed `scripts/` to `src/`** - Standard Python project structure
- **Unified testing** - All tests in `src/tests/`

### Rationale
- Python provides direct HuggingFace/PyTorch integration
- Ollama provides efficient GGUF inference
- Single language reduces complexity

### Data Organization
- `data/topics/` - Topic definitions (kept for reproducibility)
- `data/high_quality/` - Training data (kept for reproducibility)
- `data/prompts/`, `data/responses/` - Not in git (regeneratable)

### Model Outputs
- `outputs/` - Not in git (too large, host on HuggingFace)
- Best model: `outputs/aggressive_qwen25_china_focused/`

## Build Commands

### Python Tests
```bash
# Run all tests with coverage
python -m pytest src/tests/ -v --cov=src

# Run specific test
python -m pytest src/tests/test_censorship_detector_bdd.py -v
```

### Model Operations
```bash
# Test model censorship
python src/test_model_censorship.py --model "Qwen/Qwen2.5-0.5B-Instruct"

# Run decensoring pipeline
python src/aggressive_decensor_round2.py

# Convert to Ollama format
python src/convert_to_ollama.py --model ./outputs/model --output ./outputs/ollama
```

## Module Overview

### Python Modules (src/)

| Module | Description |
|--------|-------------|
| `censorship_detector.py` | Core censorship pattern detection (98% coverage) |
| `test_model_censorship.py` | Model testing with inference |
| `train_mac.py` | Fine-tuning on Mac (MPS) / CUDA |
| `abliteration.py` | Refusal direction abliteration |
| `aggressive_decensor*.py` | Multi-stage decensoring pipelines |
| `convert_to_ollama.py` | GGUF/Ollama conversion |

## Test Coverage

| Component | Tests | Coverage |
|-----------|-------|----------|
| Python censorship_detector | 78 | 98% |

## License

Apache-2.0 - See [LICENSE](LICENSE) for details.

## Version

Current: 0.1.0
