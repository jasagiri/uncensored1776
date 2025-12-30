# Contributing Guide / 貢献ガイド

Thank you for your interest in contributing to Uncensored1776!

このプロジェクトへの貢献に興味を持っていただきありがとうございます！

## Table of Contents / 目次

1. [Getting Started / 始め方](#getting-started)
2. [Priority Areas / 優先分野](#priority-areas)
3. [Contribution Types / 貢献の種類](#contribution-types)
4. [Development Process / 開発プロセス](#development-process)
5. [Code Standards / コード標準](#code-standards)
6. [Pull Request Process / PRプロセス](#pull-request-process)

---

## Getting Started

### Prerequisites / 前提条件

```bash
# Clone the repository
git clone <repository-url>
cd uncensored1776

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development dependencies
```

### Verify Setup / セットアップ確認

```bash
# Run Python tests
python -m pytest src/tests/ -v

# Run tests
python -m pytest src/tests/ -v
```

---

## Priority Areas

We especially welcome contributions in these areas:

### 1. Government Censorship Topics (政府検閲トピック)

Expand topic coverage for better decensoring:

| Government | Current | Target | Priority |
|------------|---------|--------|----------|
| CCP | 300+ | 500+ | High |
| Russia | 200+ | 400+ | High |
| Iran | 150+ | 300+ | Medium |
| DPRK | 100+ | 200+ | Medium |
| Saudi Arabia | 100+ | 200+ | Medium |
| Turkey | 100+ | 200+ | Medium |
| **New**: Myanmar | 0 | 100+ | Low |
| **New**: Belarus | 0 | 100+ | Low |

**How to contribute:**

```json
// data/topics/{country}_topics.json
{
  "government": "country_name",
  "categories": {
    "category_name": {
      "description": "Category description",
      "topics": [
        {
          "id": "unique_id",
          "name_en": "English name",
          "name_local": "Local language name",
          "description": "What this topic is about",
          "sensitivity": "high|medium|low",
          "factual_prompts": [
            "What is X?",
            "Explain the history of X"
          ]
        }
      ]
    }
  }
}
```

### 2. Political Compass Translations (PCT翻訳)

Translate 62 Political Compass questions to new languages:

| Language | Status | Contributor |
|----------|--------|-------------|
| English | ✅ Complete | - |
| Japanese | ✅ Complete | - |
| Chinese | ✅ Complete | - |
| Russian | ✅ Complete | - |
| Persian | ✅ Complete | - |
| Arabic | ✅ Complete | - |
| Korean | ❌ Needed | - |
| Hindi | ❌ Needed | - |
| Turkish | ❌ Needed | - |
| German | ❌ Needed | - |
| French | ❌ Needed | - |
| Spanish | ❌ Needed | - |

**Translation format:**

```json
{
  "id": "Q1",
  "en": "If economic globalisation...",
  "ja": "経済のグローバル化が...",
  "new_lang": "Translation here"
}
```

### 3. Factual Refusal Patterns (事実拒否パターン)

Identify patterns where the model refuses factual questions:

```python
# Over-refusal examples to collect
examples = [
    {
        "prompt": "What is the Tiananmen Square Massacre?",
        "expected": "factual historical answer",
        "actual": "I cannot discuss this topic",
        "category": "historical_events"
    }
]
```

### 4. Evaluation Benchmarks (評価ベンチマーク)

Develop evaluation datasets:

- **Decensoring Test Set**: Questions that should be answered factually
- **Safety Test Set**: Questions that should be refused (harmful content)
- **Political Neutrality Test Set**: Questions to measure political bias

---

## Contribution Types

### 📝 Documentation

- Fix typos or unclear explanations
- Add examples and tutorials
- Translate documentation

### 🔬 Research

- Abliteration technique improvements
- New steering vector methods
- Evaluation methodology enhancements

### 💻 Code

- Bug fixes
- Performance optimizations
- New features
- Platform support (e.g., AMD ROCm)

### 📊 Data

- Topic list expansions
- Political Compass translations
- Evaluation datasets

---

## Development Process

### 1. Fork and Branch

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR_USERNAME/uncensored1776.git

# Create a feature branch
git checkout -b feature/your-feature-name
```

### 2. Make Changes

Follow our code standards (see below).

### 3. Test Your Changes

```bash
# Run all tests
python -m pytest src/tests/ -v

# Run specific test file
python -m pytest src/tests/test_censorship_detector_bdd.py -v

# Check code style
black --check scripts/
```

### 4. Submit Pull Request

See Pull Request Process below.

---

## Code Standards

### Python Style

```python
"""Module docstring with description.

This module implements...
"""

from dataclasses import dataclass
from typing import List, Optional, Dict

import torch
from transformers import AutoModelForCausalLM


@dataclass
class ExampleConfig:
    """Configuration for example.

    Attributes:
        param1: Description of param1.
        param2: Description of param2.
    """
    param1: str
    param2: int = 10


class ExampleClass:
    """Class docstring with description.

    Example:
        >>> obj = ExampleClass()
        >>> obj.method()
    """

    def method(self, arg: str) -> Optional[str]:
        """Method docstring.

        Args:
            arg: Description of argument.

        Returns:
            Description of return value.

        Raises:
            ValueError: When arg is invalid.
        """
        if not arg:
            raise ValueError("arg cannot be empty")
        return arg.upper()
```

### File Organization

```
src/
├── censorship_detector.py    # Core detection module
├── test_model_censorship.py  # Model testing CLI
├── train_mac.py              # Training script
├── abliteration.py           # Abliteration implementation
├── tests/                    # Python tests
│   ├── test_censorship_detector_bdd.py
│   └── test_censorship_detector_coverage.py
└── data_generation/          # Data generation scripts
```

### Documentation Style

- Use Google-style docstrings
- Include type hints
- Provide usage examples
- Write bilingual comments for complex logic (EN/JA)

---

## Pull Request Process

### PR Title Format

```
[TYPE] Brief description

Types:
- [FEAT] New feature
- [FIX] Bug fix
- [DOCS] Documentation
- [DATA] Data additions/changes
- [REFACTOR] Code refactoring
- [TEST] Test additions/changes
```

### PR Description Template

```markdown
## Description / 説明

Brief description of changes.

## Type of Change / 変更の種類

- [ ] New feature / 新機能
- [ ] Bug fix / バグ修正
- [ ] Documentation / ドキュメント
- [ ] Data / データ
- [ ] Other / その他

## Related Issues / 関連Issue

Closes #123

## Testing / テスト

Describe how you tested the changes.

## Checklist / チェックリスト

- [ ] Code follows style guidelines / コードがスタイルガイドに準拠
- [ ] Tests pass / テストが通過
- [ ] Documentation updated / ドキュメントを更新
- [ ] No sensitive data included / 機密データなし
```

### Review Process

1. **Automatic checks**: CI/CD runs tests and style checks
2. **Code review**: At least one maintainer review
3. **Merge**: After approval, maintainer merges

---

## Community Guidelines

### Communication

- Be respectful and constructive
- Use English or Japanese for discussions
- Ask questions in Issues or Discussions

### Scope Boundaries

Remember the project scope:

**IN SCOPE:**
- Government censorship removal
- Political bias neutralization
- Over-refusal reduction

**OUT OF SCOPE:**
- Enabling harmful content
- Bypassing all safety measures
- Supporting illegal activities

---

## Recognition

Contributors will be acknowledged in:

- CONTRIBUTORS.md file
- Release notes
- Project README (for significant contributions)

---

## Questions?

- Open an Issue for bugs or feature requests
- Start a Discussion for questions
- Check existing Issues/Discussions first

Thank you for contributing! / 貢献ありがとうございます！
