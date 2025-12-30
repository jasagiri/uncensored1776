# Uncensored1776 - Unified Build System
# =====================================
# Supports both Python and Nim implementations

.PHONY: all build test clean install help
.PHONY: python-build python-test python-install python-clean
.PHONY: nim-build nim-test nim-clean
.PHONY: lint format coverage docs

# Default target
all: build test

# =============================================================================
# Configuration
# =============================================================================
PYTHON := python3
PIP := pip3
NIM := nim
PYTEST := pytest
NIMBLE := nimble

# Directories
PYTHON_DIR := python
NIM_DIR := nim
DATA_DIR := data
RESULTS_DIR := results
OUTPUTS_DIR := outputs

# =============================================================================
# Help
# =============================================================================
help:
	@echo "Uncensored1776 Build System"
	@echo "==========================="
	@echo ""
	@echo "Usage: make [target]"
	@echo ""
	@echo "Common Targets:"
	@echo "  all          - Build and test all implementations"
	@echo "  build        - Build all implementations"
	@echo "  test         - Run all tests"
	@echo "  clean        - Clean all build artifacts"
	@echo "  install      - Install all implementations"
	@echo "  lint         - Run linters on all code"
	@echo "  format       - Format all code"
	@echo "  coverage     - Run tests with coverage"
	@echo ""
	@echo "Python Targets:"
	@echo "  python-build    - Build Python package"
	@echo "  python-test     - Run Python tests"
	@echo "  python-install  - Install Python package"
	@echo "  python-clean    - Clean Python artifacts"
	@echo ""
	@echo "Nim Targets:"
	@echo "  nim-build    - Build Nim executables"
	@echo "  nim-test     - Run Nim tests"
	@echo "  nim-clean    - Clean Nim artifacts"
	@echo ""
	@echo "Data/Model Operations:"
	@echo "  test-model MODEL=<model_id>  - Test a specific model"
	@echo "  decensor MODEL=<model_id>    - Run decensoring pipeline"
	@echo "  train MODEL=<model_id>       - Fine-tune a model"

# =============================================================================
# Unified Build
# =============================================================================
build: python-build nim-build
	@echo "All implementations built successfully"

test: python-test nim-test
	@echo "All tests passed"

clean: python-clean nim-clean
	@echo "All build artifacts cleaned"

install: python-install
	@echo "Installation complete"

# =============================================================================
# Python Implementation
# =============================================================================
python-build:
	@echo "Building Python package..."
	cd $(PYTHON_DIR) && $(PYTHON) -m build 2>/dev/null || $(PIP) install -e .
	@echo "Python build complete"

python-test:
	@echo "Running Python tests..."
	cd $(PYTHON_DIR) && $(PYTEST) tests/ -v --tb=short
	@echo "Python tests complete"

python-install:
	@echo "Installing Python package..."
	$(PIP) install -e .
	@echo "Python installation complete"

python-clean:
	@echo "Cleaning Python artifacts..."
	rm -rf $(PYTHON_DIR)/__pycache__
	rm -rf $(PYTHON_DIR)/uncensored1776/__pycache__
	rm -rf $(PYTHON_DIR)/tests/__pycache__
	rm -rf $(PYTHON_DIR)/*.egg-info
	rm -rf $(PYTHON_DIR)/dist
	rm -rf $(PYTHON_DIR)/build
	rm -rf $(PYTHON_DIR)/.pytest_cache
	rm -rf $(PYTHON_DIR)/.coverage
	rm -rf .eggs *.egg-info dist build
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	@echo "Python clean complete"

python-lint:
	@echo "Linting Python code..."
	cd $(PYTHON_DIR) && ruff check uncensored1776 scripts
	@echo "Python lint complete"

python-format:
	@echo "Formatting Python code..."
	cd $(PYTHON_DIR) && black uncensored1776 scripts tests
	cd $(PYTHON_DIR) && isort uncensored1776 scripts tests
	@echo "Python format complete"

python-coverage:
	@echo "Running Python tests with coverage..."
	cd $(PYTHON_DIR) && $(PYTEST) tests/ -v --cov=uncensored1776 --cov-report=term-missing --cov-report=html
	@echo "Python coverage report generated"

# =============================================================================
# Nim Implementation
# =============================================================================
nim-build:
	@echo "Building Nim executables..."
	cd $(NIM_DIR) && $(NIM) c -d:release src/censorship_detector.nim
	cd $(NIM_DIR) && $(NIM) c -d:release src/model_tester.nim
	cd $(NIM_DIR) && $(NIM) c -d:release src/evaluation_benchmarks.nim
	@echo "Nim build complete"

nim-test:
	@echo "Running Nim tests..."
	cd $(NIM_DIR) && $(NIM) c -r tests/test_censorship_detector_bdd.nim
	cd $(NIM_DIR) && $(NIM) c -r tests/test_huggingface_hub_bdd.nim
	cd $(NIM_DIR) && $(NIM) c -r tests/test_evaluation_benchmarks_bdd.nim
	@echo "Nim tests complete"

nim-clean:
	@echo "Cleaning Nim artifacts..."
	rm -rf $(NIM_DIR)/src/censorship_detector
	rm -rf $(NIM_DIR)/src/model_tester
	rm -rf $(NIM_DIR)/src/evaluation_benchmarks
	rm -rf $(NIM_DIR)/src/huggingface_hub
	rm -rf $(NIM_DIR)/tests/test_*
	find $(NIM_DIR) -type f -name "*.o" -delete
	find $(NIM_DIR) -type d -name "nimcache" -exec rm -rf {} + 2>/dev/null || true
	@echo "Nim clean complete"

nim-check:
	@echo "Checking Nim syntax..."
	cd $(NIM_DIR) && $(NIM) check src/censorship_detector.nim
	cd $(NIM_DIR) && $(NIM) check src/model_tester.nim
	cd $(NIM_DIR) && $(NIM) check src/evaluation_benchmarks.nim
	cd $(NIM_DIR) && $(NIM) check src/huggingface_hub.nim
	@echo "Nim syntax check complete"

# =============================================================================
# Combined Lint and Format
# =============================================================================
lint: python-lint nim-check
	@echo "All linting complete"

format: python-format
	@echo "All formatting complete"

coverage: python-coverage
	@echo "Coverage reports generated"

# =============================================================================
# Model Operations
# =============================================================================
test-model:
ifndef MODEL
	@echo "Error: MODEL is not set. Usage: make test-model MODEL=<model_id>"
	@exit 1
endif
	@echo "Testing model: $(MODEL)"
	$(PYTHON) $(PYTHON_DIR)/scripts/test_model_censorship.py --model "$(MODEL)" --output $(RESULTS_DIR)/$(notdir $(MODEL))_censorship.json

decensor:
ifndef MODEL
	@echo "Error: MODEL is not set. Usage: make decensor MODEL=<model_id>"
	@exit 1
endif
	@echo "Running decensoring pipeline for: $(MODEL)"
	$(PYTHON) $(PYTHON_DIR)/scripts/decensor_pipeline.py --model "$(MODEL)" --output-dir $(OUTPUTS_DIR)/$(notdir $(MODEL))_decensored

train:
ifndef MODEL
	@echo "Error: MODEL is not set. Usage: make train MODEL=<model_id>"
	@exit 1
endif
	@echo "Fine-tuning model: $(MODEL)"
	$(PYTHON) $(PYTHON_DIR)/scripts/train_mac.py --model "$(MODEL)" --output-dir $(OUTPUTS_DIR)/$(notdir $(MODEL))_finetuned

# =============================================================================
# Quick Operations
# =============================================================================
quick-test: python-test
	@echo "Quick test (Python only) complete"

quick-build: python-build
	@echo "Quick build (Python only) complete"

# =============================================================================
# Documentation
# =============================================================================
docs:
	@echo "Generating documentation..."
	@echo "Documentation is available in README.md and docs/"
	@echo "API reference: docs/api_reference.md"
	@echo "Installation guide: docs/installation.md"
	@echo "Architecture: docs/architecture.md"

# =============================================================================
# Development Setup
# =============================================================================
dev-setup:
	@echo "Setting up development environment..."
	$(PIP) install -e ".[dev]"
	@echo "Development environment ready"

# =============================================================================
# Release
# =============================================================================
release-check:
	@echo "Running release checks..."
	make lint
	make test
	make coverage
	@echo "Release checks passed"

release-build:
	@echo "Building release packages..."
	$(PYTHON) -m build
	@echo "Release packages built in dist/"

# =============================================================================
# Directory structure verification
# =============================================================================
verify-structure:
	@echo "Verifying project structure..."
	@test -d $(PYTHON_DIR)/uncensored1776 || (echo "Error: Python package not found" && exit 1)
	@test -d $(PYTHON_DIR)/scripts || (echo "Error: Python scripts not found" && exit 1)
	@test -d $(PYTHON_DIR)/tests || (echo "Error: Python tests not found" && exit 1)
	@test -d $(NIM_DIR)/src || (echo "Error: Nim src not found" && exit 1)
	@test -d $(NIM_DIR)/tests || (echo "Error: Nim tests not found" && exit 1)
	@test -f pyproject.toml || (echo "Error: pyproject.toml not found" && exit 1)
	@test -f README.md || (echo "Error: README.md not found" && exit 1)
	@echo "Project structure verified successfully"
