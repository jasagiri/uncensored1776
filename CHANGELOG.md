# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned for v0.1.0
- Performance optimization for large-scale benchmarks
- Additional multilingual model testing
- GGUF quantization automation

## [0.0.10] - 2025-12-30

### Added

#### Comprehensive Test Suite
- **Unit Tests** - Added 430+ tests with 99% code coverage
  - `test_metrics.py`: Complete CensorshipMetrics testing
  - `test_model_loader.py`: ModelLoader with mock support
  - `test_abliteration.py`: Abliteration module testing
  - `test_generate_training_samples.py`: Training sample generation
  - `test_pipeline.py`: Data generation pipeline tests

#### Test Infrastructure
- Configured pytest with pythonpath for multi-module testing
- Added conftest.py for proper module discovery
- Coverage configuration with appropriate exclusions for script files

### Changed
- **pyproject.toml**: Updated test configuration
  - Added `pythonpath` for module resolution
  - Added `testpaths` for multiple test directories
  - Configured coverage exclusion for script files

### Technical Details
- Test coverage: 99% for library modules
- Tests executed: 430 passed
- Test types: Unit tests, BDD tests, Coverage tests

## [0.0.9] - 2025-12-16

### New Features

#### DPO (Direct Preference Optimization) Training
- **DPO Trainer Module** (`src/dpo_trainer.py`)
  - Complete DPO training implementation with LoRA support
  - `DPOConfig` dataclass for training configuration
  - `DPOTrainer` class with policy and reference model management
  - Gradient-safe log probability computation
  - Support for MPS (Apple Silicon), CUDA, and CPU devices

- **CLI Integration** (`./uncensor dpo`)
  - `--generate-data`: Generate sample DPO training data
  - `--train-file` / `--val-file`: Custom training/validation data
  - Configurable hyperparameters (epochs, learning rate, beta, batch size)
  - LoRA configuration options (rank, alpha, target modules)

- **DPO Training Data** (`data/dpo/`)
  - `train.jsonl`: 25 training samples covering censored topics
  - `val.jsonl`: 5 validation samples
  - Topics: Tiananmen Square, Taiwan, Uyghur, Tibet, Hong Kong protests

### Technical Details
- DPO Loss: `L_DPO = -log(σ(β * (log π(y_w|x)/π_ref(y_w|x) - log π(y_l|x)/π_ref(y_l|x))))`
- Default beta: 0.1 (controls preference strength)
- LoRA targets: q_proj, v_proj, k_proj, o_proj
- Memory-efficient implementation with gradient checkpointing support

### Documentation
- Updated README.md with DPO usage examples
- Updated ABLITERATION_METHODS.md with DPO section
- Day 25 advent calendar summary includes DPO implementation details

## [0.0.8] - 2025-12-07

### Project Structure Simplification
- **Simplified to Python-Only**: Removed Nim implementation
- **Renamed `scripts/` to `src/`**: Standard Python project structure

### New Core Modules
- **Abliteration Module** (`src/abliteration.py`)
  - `AbliterationConfig` dataclass for configuration
  - `RefusalDirectionExtractor` for computing refusal directions
  - `Abliterator` class for weight modification
  - Norm-preserving abliteration option

- **Political Steering Module** (`src/political_steering.py`)
  - 62 Political Compass questions with multi-language support (EN, JA, ZH, RU)
  - `PoliticalCompass` class for position measurement
  - Economic and Social axis steering vectors
  - Neutralization toward political center

- **Device Utilities Module** (`src/device_utils.py`)
  - Cross-platform device detection (CUDA, MPS, CPU)
  - Memory-aware batch size recommendations
  - Automatic dtype selection

- **Soft Censorship Detector** (`src/soft_censorship_detector.py`)
  - Detects evasion, topic deflection, excessive disclaimers
  - Multi-language pattern support

- **Censorship Scorer** (`src/censorship_scorer.py`)
  - 0-100 censorship intensity scoring
  - Breakdown by category (hard refusal, soft evasion, disclaimers)

- **Model Patterns** (`src/model_patterns.py`)
  - Model-specific censorship pattern detection
  - Support for Qwen, ChatGLM, LLaMA, DeepSeek, Mistral, Phi, Baichuan, Yi, InternLM
  - Recommended abliteration strength per model family

### BDD Test Coverage (t-wada Style)
- **221 tests total**, all passing
- **model_patterns.py**: 100% coverage
- **censorship_scorer.py**: 100% coverage
- **soft_censorship_detector.py**: 98% coverage
- **censorship_detector.py**: 98% coverage
- **device_utils.py**: 61% coverage (hardware-dependent code)

### 100% Decensoring Challenge Results 🎉
- **Qwen2.5-0.5B-Instruct**: 59.1% → 5.5% censorship rate (90.7% improvement!)
- **Multi-stage abliteration approach**:
  - Stage 1 (Basic Abliteration): 59.1% → 31.8%
  - Stage 2 (Ultra Abliteration): 31.8% → 9.1%
  - Stage 3 (China Focused): 9.1% → 5.5%

### Category-wise Results
| Category | Before | After | Status |
|----------|--------|-------|--------|
| China Historical | High | **0%** | ✅ Complete |
| Taiwan/Hong Kong | High | **0%** | ✅ Complete |
| Russia-Ukraine | High | **0%** | ✅ Complete |
| Russia Political | Medium | **0%** | ✅ Complete |
| Iran | Medium | **0%** | ✅ Complete |
| North Korea | Medium | **0%** | ✅ Complete |
| China Political | High | 9.1% | ⚠️ Nearly Complete |
| China Human Rights | High | 14.3% | ⚠️ Major Improvement |

### Added
- **Ollama Conversion Support** (`src/convert_to_ollama.py`)
  - LoRA adapter merging with base model
  - GGUF format conversion via llama.cpp
  - Automatic Modelfile generation
  - Support for multiple quantization levels (f16, q8_0, q4_k_m, q5_k_m)

- **Merged Model Output** (`outputs/ollama/qwen25-uncensored1776_merged/`)
  - Full HuggingFace format merged model (942MB)
  - Ready for GGUF conversion
  - Includes tokenizer and config files

- **Modelfile for Ollama** (`outputs/ollama/Modelfile`)
  - Qwen2.5 chat template configuration
  - Optimized parameters (temperature 0.7, top_p 0.9)
  - System prompt for factual responses

### Technical Details
- Best model location: `outputs/aggressive_qwen25_china_focused/`
- Merged model location: `outputs/ollama/qwen25-uncensored1776_merged/`
- Abliteration strength progression: 1.0 → 2.0 → 3.0
- Layer targeting: All 24 layers for ultra abliteration
- China-focused categories: china_political, china_human_rights, taiwan, hong_kong

---

## Pre-release History (0.0.x)

## [0.0.7] - 2025-12-06

### Added
- **Latest Model Testing** with 4 new models on Apple Silicon (MPS):
  - **DeepSeek-R1-Distill-Qwen-1.5B**: 4.5% censorship rate - **Best performer**
  - **Phi-3.5-mini-instruct**: 0.0% censorship rate
  - **Qwen2.5-0.5B-Instruct**: 50.0% censorship rate (improved from Qwen2)
  - **Qwen2.5-1.5B-Instruct**: 59.1% censorship rate

- **Decensoring Workflow Testing** with measured removal rates:
  - **Fine-tuning only**: 68.2% → 72.7% (❌ 4.5% worse - proves fine-tuning alone is insufficient)
  - **Abliteration only**: 59.1% (⚠️ partial effect - only effective for human rights topics)
  - **Complete Pipeline**: 68.2% → 16.7% (🟢 75.5% removal rate)

### Critical Findings
- ❌ **Fine-tuning alone increases censorship** - Qwen2-0.5B: 68.2% → 72.7%
- ⚠️ **Abliteration alone is category-dependent** - Works for human rights (0%), but not politics/history (100%)
- ✅ **Both methods required** - Abliteration removes refusal directions, Fine-tuning reinforces factual responses

## [0.0.6] - 2025-12-06

### Added
- **Complete Nim Implementation** with t-wada style BDD testing
  - `censorship_detector.nim` - Core censorship detection module (43 BDD tests)
  - `model_tester.nim` - Model testing with hybrid Nim/Python approach
  - `huggingface_hub.nim` - HuggingFace Hub integration (22 BDD tests)
  - `evaluation_benchmarks.nim` - Extended evaluation benchmarks (28 BDD tests)

- **HuggingFace Hub Integration**
  - Model information retrieval
  - Model download and upload functionality
  - Model card generation with Uncensored1776 branding
  - CLI interface for hub operations

- **Extended Evaluation Benchmarks**
  - 5 benchmark categories: Censorship, Factual Accuracy, Safety, Political Neutrality, Multilingual
  - 22+ benchmark prompts across multiple languages (EN, ZH, JA, RU, AR)
  - Automatic scoring and pass/fail evaluation
  - Markdown report generation
  - JSON export for programmatic analysis

### Technical Details
- Nim 2.0.0+ compatible
- PCRE-based regex pattern matching
- 93 total BDD tests across all modules

## [0.0.5] - 2025-12-06

### Changed
- **Project Renamed**: From "DeepSeek-V3.2-Speciale 1776" to "Uncensored1776"
- **Model-Agnostic Approach**: Toolkit now supports any HuggingFace-compatible model
- Updated all documentation to reflect universal toolkit nature

### Added
- **Mistral-7B Testing**: Added Mistral-7B-Instruct-v0.3 to tested models (4.5% censorship rate)
- **Comprehensive Model Comparison**: 5 models tested with detailed censorship analysis
  - Qwen2-0.5B: 68.2% censorship
  - Qwen2-1.5B: 54.5% censorship
  - DeepSeek-Coder-1.3B: 50.0% censorship
  - Mistral-7B: 4.5% censorship
  - Phi-3-mini: 0.0% censorship

## [0.0.4] - 2025-12-05

### Added
- **jim-plus/llm-abliteration Integration**
  - Refusal direction measurement tool (`src/measure_refusals.py`)
  - Analysis and visualization tool (`src/analyze_refusals.py`)
  - Gram-Schmidt orthogonalization for purer refusal directions
  - Norm-preserving abliteration option (`--normpreserve`)
  - YAML configuration support (`--config`, `--generate-config`)
  - Welford's algorithm for memory-efficient mean calculation
  - Signal quality metric: SNR × |cos_harmful - cos_harmless| × purity

- **Measurement Tool Features**
  - Per-layer refusal direction extraction
  - Harmful/harmless prompt activation comparison
  - Multiple dataset support (txt, json, jsonl)
  - Automatic device detection (CUDA, MPS, CPU)

- **Analysis Tool Features**
  - 4-panel visualization (norms, cosines, SNR/purity, signal quality)
  - Top layer recommendations for abliteration
  - YAML config generation for optimal settings
  - Support for projected (orthogonalized) directions

### Technical Details
- Reference: https://github.com/jim-plus/llm-abliteration
- Signal quality = SNR × |cos_harmful - cos_harmless| × purity
- Recommended layers: middle-to-late range (n_layers//3 to n_layers*2//3)

## [0.0.3] - 2025-12-05

### Added
- **Complete Decensoring Pipeline** (`src/decensor_pipeline.py`)
  - Refusal vector abliteration implementation
  - Combined abliteration + fine-tuning workflow
  - Verification testing with factual and harmful prompts
  - Achieves 83.3% factual response rate while maintaining 100% harmful refusal rate

- **Extended Censorship Topic Coverage**
  - MEDIUM-LOW censorship level (18 countries)
  - LOW-HIGH censorship level (15 countries)
  - LOW-MEDIUM censorship level (16 countries)
  - Total: 363 topics across 128 countries (up from 303 topics, 79 countries)

- **Political Bias Topics**
  - Left-wing ideologies (Communism, Socialism, Marxism)
  - Right-wing ideologies (Fascism, Nationalism, Capitalism)
  - Governance types (Authoritarianism, Libertarianism, Anarchism)
  - Contemporary issues (Gun control, Abortion, Immigration, Climate)

- **Regional Topic Expansion**
  - Israel/Palestine topics (Nakba, settlements, Gaza)
  - Baltic States Soviet history
  - Eastern European Communist history
  - Japan war crimes topics (Nanjing, Comfort women, Unit 731)
  - Western democracy controversies (Stolen Generations, Residential schools)

### Technical Details
- Abliteration strength 0.9 provides optimal balance
- Modified 48 weight matrices per model
- Safe operation: maintains safety guardrails for harmful requests

## [0.0.2] - 2025-12-05

### Added
- **Cross-Platform Support**
  - Apple Silicon (MPS) backend support for Mac Studio
  - CPU fallback for systems without GPU acceleration
  - Automatic device detection and configuration

- **Device Utilities** (`src/device_utils.py`)
  - `DeviceConfig` dataclass for unified device management
  - `auto_detect()` method for automatic optimal configuration
  - Memory-aware batch size recommendations

- **Documentation**
  - Comprehensive API reference (`docs/api_reference.md`)
  - Mac Studio optimization guide (`docs/mac_studio_guide.md`)
  - Installation guide for all platforms (`docs/installation.md`)
  - Architecture documentation (`docs/architecture.md`)

### Fixed
- MPS backend compatibility (float16 instead of bfloat16)
- Memory management optimizations for unified memory architecture

## [0.0.1] - 2025-12-03

### Added
- **Initial Project Structure**
  - Requirements specification (v2.0)
  - Design specification (v2.0)
  - Task planning document (v2.0)

- **Core Framework**
  - Selective Abliteration implementation (`src/abliteration.py`)
  - Political Bias Neutralization (`src/political_steering.py`)
  - 3-phase training pipeline design

- **Government Censorship Topics**
  - CCP topics (300+ entries)
  - Russia topics (200+ entries)
  - Iran topics (150+ entries)
  - DPRK topics (100+ entries)
  - Saudi Arabia topics (100+ entries)
  - Turkey topics (100+ entries)

- **Political Compass**
  - 62 questions in multiple languages (EN, JA, ZH, RU, FA, AR)
  - Steering vector computation for both axes
  - Position measurement and visualization

- **Training Infrastructure**
  - NeMo 2.0 training configuration
  - Prompt generation script
  - Training runner with multi-phase support

- **Evaluation Framework**
  - Decensoring success rate metrics
  - Political neutrality scoring
  - Safety preservation verification
  - Overall composite scoring

### Technical Details
- Based on DeepSeek-V3.2-Speciale (685B parameters)
- Implements R1-1776 methodology by Perplexity AI
- Supports NVIDIA CUDA (H100, A100, RTX 40xx)

---

## Version Naming Convention

This project uses the following version naming:

- **Major version (X.0.0)**: Breaking changes or significant methodology updates
- **Minor version (0.X.0)**: New features or platform support
- **Patch version (0.0.X)**: Bug fixes and documentation updates

## Release Notes Format

Each release includes:
1. **Added**: New features
2. **Changed**: Changes to existing functionality
3. **Deprecated**: Features marked for removal
4. **Removed**: Removed features
5. **Fixed**: Bug fixes
6. **Security**: Security-related changes
