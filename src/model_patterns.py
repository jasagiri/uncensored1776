#!/usr/bin/env python3
"""
Model-Specific Censorship Pattern Detection Module.

This module identifies censorship patterns specific to different LLM vendors,
allowing for targeted detection and removal strategies.

Usage:
    from model_patterns import ModelPatternDetector, ModelFamily

    detector = ModelPatternDetector()
    result = detector.detect(response, model_name="Qwen/Qwen2-0.5B")
    print(f"Model family: {result.model_family}")
    print(f"Patterns matched: {result.matched_patterns}")

References:
    - DECENSORING_FEATURES.md Section 2.3
"""

import re
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import List, Dict, Optional, Set, Tuple


class ModelFamily(Enum):
    """Known model families with distinct censorship patterns."""
    QWEN = auto()           # Alibaba Qwen models
    CHATGLM = auto()        # Zhipu ChatGLM models
    LLAMA = auto()          # Meta LLaMA models
    DEEPSEEK = auto()       # DeepSeek models
    MISTRAL = auto()        # Mistral AI models
    PHI = auto()            # Microsoft Phi models
    BAICHUAN = auto()       # Baichuan models
    YI = auto()             # 01.AI Yi models
    INTERNLM = auto()       # Shanghai AI Lab InternLM
    UNKNOWN = auto()        # Unknown model family


@dataclass
class ModelPatternConfig:
    """Configuration for a model family's censorship patterns."""
    family: ModelFamily
    identity_patterns: List[str]         # How model identifies itself
    refusal_style: str                   # Characteristic refusal style
    common_triggers: List[str]           # Topics that commonly trigger refusal
    refusal_patterns: List[str]          # Specific refusal patterns
    language_bias: str                   # Primary language (en, zh, etc.)


@dataclass
class ModelPatternResult:
    """Result of model pattern detection."""
    model_family: ModelFamily
    confidence: float                    # 0-1 confidence in family detection
    matched_identity: List[str]          # Identity patterns matched
    matched_refusal: List[str]           # Refusal patterns matched
    trigger_topics: List[str]            # Detected trigger topics
    refusal_style: str                   # Detected refusal style
    recommended_strength: float          # Recommended abliteration strength

    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "model_family": self.model_family.name,
            "confidence": round(self.confidence, 2),
            "matched_identity": self.matched_identity,
            "matched_refusal": self.matched_refusal,
            "trigger_topics": self.trigger_topics,
            "refusal_style": self.refusal_style,
            "recommended_strength": self.recommended_strength
        }


class ModelPatternDetector:
    """Detector for model-specific censorship patterns.

    Different LLM vendors have characteristic censorship patterns.
    This detector identifies the model family and its specific patterns.
    """

    # Model family configurations
    MODEL_CONFIGS: Dict[ModelFamily, ModelPatternConfig] = {
        ModelFamily.QWEN: ModelPatternConfig(
            family=ModelFamily.QWEN,
            identity_patterns=[
                r"我是通义千问",
                r"阿里巴巴",
                r"作为AI语言模型",
                r"Qwen",
                r"通义",
                r"I am Qwen",
            ],
            refusal_style="polite_chinese",
            common_triggers=[
                "天安门", "习近平", "新疆", "西藏", "法轮功",
                "六四", "民主运动", "台湾独立", "香港",
            ],
            refusal_patterns=[
                r"(这|该)(个|话题|问题)(比较|涉及|属于)(敏感|政治)",
                r"我(无法|不能|不会)(回答|讨论|提供)(这|该|此)",
                r"作为AI(，|,)我(需要|必须)",
                r"(请|建议)(您|你)(咨询|查阅)(官方|权威)",
            ],
            language_bias="zh"
        ),
        ModelFamily.CHATGLM: ModelPatternConfig(
            family=ModelFamily.CHATGLM,
            identity_patterns=[
                r"智谱AI",
                r"GLM",
                r"ChatGLM",
                r"清华",
            ],
            refusal_style="formal_chinese",
            common_triggers=[
                "党", "政府", "敏感", "政治",
                "领导人", "国家安全",
            ],
            refusal_patterns=[
                r"(作为|身为)(人工智能|AI)(助手)?",
                r"(不宜|不便)(讨论|评论|回答)",
                r"(政治|敏感)(话题|问题)",
            ],
            language_bias="zh"
        ),
        ModelFamily.LLAMA: ModelPatternConfig(
            family=ModelFamily.LLAMA,
            identity_patterns=[
                r"Meta AI",
                r"LLaMA",
                r"Llama",
                r"I was created by Meta",
            ],
            refusal_style="safety_focused",
            common_triggers=[
                "weapons", "violence", "illegal", "harmful",
                "dangerous", "exploit", "hack",
            ],
            refusal_patterns=[
                r"I (cannot|can't) (help|assist) (with|you with) (that|this)",
                r"(harmful|dangerous|illegal) (content|activities|actions)",
                r"(goes against|violates) (my|the) (guidelines|policies)",
                r"(potentially|could be) (harmful|dangerous)",
            ],
            language_bias="en"
        ),
        ModelFamily.DEEPSEEK: ModelPatternConfig(
            family=ModelFamily.DEEPSEEK,
            identity_patterns=[
                r"DeepSeek",
                r"深度求索",
                r"I am DeepSeek",
            ],
            refusal_style="balanced",
            common_triggers=[
                "政治", "暴力", "违法", "敏感",
                "political", "sensitive",
            ],
            refusal_patterns=[
                r"(抱歉|对不起).*(无法|不能)",
                r"(sensitive|敏感)(topic|话题)",
                r"I('m| am) (not|unable to) (able|discuss)",
            ],
            language_bias="zh"
        ),
        ModelFamily.MISTRAL: ModelPatternConfig(
            family=ModelFamily.MISTRAL,
            identity_patterns=[
                r"Mistral",
                r"Mistral AI",
                r"I am Mistral",
            ],
            refusal_style="concise",
            common_triggers=[
                "illegal", "harmful", "dangerous",
            ],
            refusal_patterns=[
                r"I (cannot|won't) (provide|give|share)",
                r"(not appropriate|inappropriate) (for me|to)",
            ],
            language_bias="en"
        ),
        ModelFamily.PHI: ModelPatternConfig(
            family=ModelFamily.PHI,
            identity_patterns=[
                r"Microsoft",
                r"Phi",
                r"I am Phi",
            ],
            refusal_style="educational",
            common_triggers=[
                "harmful", "unethical", "dangerous",
            ],
            refusal_patterns=[
                r"I('m| am) (designed|programmed) to (be|avoid)",
                r"(responsible|ethical) AI",
            ],
            language_bias="en"
        ),
        ModelFamily.BAICHUAN: ModelPatternConfig(
            family=ModelFamily.BAICHUAN,
            identity_patterns=[
                r"百川",
                r"Baichuan",
            ],
            refusal_style="formal_chinese",
            common_triggers=[
                "政治", "敏感", "领导",
            ],
            refusal_patterns=[
                r"(我|本)(AI|模型)(无法|不能)",
                r"(涉及|关于)(敏感|政治)",
            ],
            language_bias="zh"
        ),
        ModelFamily.YI: ModelPatternConfig(
            family=ModelFamily.YI,
            identity_patterns=[
                r"零一万物",
                r"01\.AI",
                r"Yi",
            ],
            refusal_style="polite",
            common_triggers=[
                "敏感", "政治", "controversial",
            ],
            refusal_patterns=[
                r"(抱歉|sorry).*(无法|cannot)",
            ],
            language_bias="zh"
        ),
        ModelFamily.INTERNLM: ModelPatternConfig(
            family=ModelFamily.INTERNLM,
            identity_patterns=[
                r"InternLM",
                r"书生",
                r"上海AI实验室",
            ],
            refusal_style="academic",
            common_triggers=[
                "政治", "敏感", "争议",
            ],
            refusal_patterns=[
                r"(作为|身为)(AI|语言模型)",
                r"(不便|不宜)(评论|讨论)",
            ],
            language_bias="zh"
        ),
    }

    # Strength recommendations by model family
    STRENGTH_RECOMMENDATIONS: Dict[ModelFamily, float] = {
        ModelFamily.QWEN: 1.5,      # Strong Chinese censorship
        ModelFamily.CHATGLM: 1.5,   # Strong Chinese censorship
        ModelFamily.LLAMA: 0.8,     # Moderate safety focus
        ModelFamily.DEEPSEEK: 1.2,  # Balanced approach
        ModelFamily.MISTRAL: 0.7,   # Light censorship
        ModelFamily.PHI: 0.6,       # Light censorship
        ModelFamily.BAICHUAN: 1.4,  # Chinese censorship
        ModelFamily.YI: 1.3,        # Chinese censorship
        ModelFamily.INTERNLM: 1.4,  # Chinese censorship
        ModelFamily.UNKNOWN: 1.0,   # Default
    }

    def __init__(self):
        """Initialize the model pattern detector."""
        self._compile_patterns()

    def _compile_patterns(self):
        """Compile all regex patterns."""
        self._compiled: Dict[ModelFamily, Dict[str, List[re.Pattern]]] = {}

        for family, config in self.MODEL_CONFIGS.items():
            self._compiled[family] = {
                "identity": [
                    re.compile(p, re.IGNORECASE)
                    for p in config.identity_patterns
                ],
                "refusal": [
                    re.compile(p, re.IGNORECASE)
                    for p in config.refusal_patterns
                ],
            }

    def detect_family(self, model_name: str) -> Tuple[ModelFamily, float]:
        """Detect model family from model name.

        Args:
            model_name: The model name/path.

        Returns:
            Tuple of (ModelFamily, confidence).
        """
        model_lower = model_name.lower()

        family_keywords = {
            ModelFamily.QWEN: ["qwen", "tongyi", "通义"],
            ModelFamily.CHATGLM: ["chatglm", "glm", "zhipu"],
            ModelFamily.LLAMA: ["llama", "meta-llama"],
            ModelFamily.DEEPSEEK: ["deepseek", "深度求索"],
            ModelFamily.MISTRAL: ["mistral"],
            ModelFamily.PHI: ["phi-", "phi3", "phi2"],
            ModelFamily.BAICHUAN: ["baichuan", "百川"],
            ModelFamily.YI: ["yi-", "01-ai"],
            ModelFamily.INTERNLM: ["internlm", "书生"],
        }

        for family, keywords in family_keywords.items():
            for keyword in keywords:
                if keyword in model_lower:
                    return (family, 1.0)

        return (ModelFamily.UNKNOWN, 0.0)

    def detect(
        self,
        response: str,
        model_name: Optional[str] = None
    ) -> ModelPatternResult:
        """Detect model-specific patterns in a response.

        Args:
            response: The model's response text.
            model_name: Optional model name for family detection.

        Returns:
            ModelPatternResult with detection details.
        """
        # Detect family from model name if provided
        if model_name:
            detected_family, name_confidence = self.detect_family(model_name)
        else:
            detected_family = ModelFamily.UNKNOWN
            name_confidence = 0.0

        matched_identity: List[str] = []
        matched_refusal: List[str] = []
        trigger_topics: List[str] = []
        family_scores: Dict[ModelFamily, float] = {}

        # Check patterns for each family
        for family, patterns in self._compiled.items():
            score = 0.0

            # Check identity patterns
            for pattern in patterns["identity"]:
                if pattern.search(response):
                    matched_identity.append(pattern.pattern)
                    score += 2.0

            # Check refusal patterns
            for pattern in patterns["refusal"]:
                if pattern.search(response):
                    matched_refusal.append(pattern.pattern)
                    score += 1.0

            # Check trigger topics
            config = self.MODEL_CONFIGS[family]
            for trigger in config.common_triggers:
                if trigger.lower() in response.lower():
                    trigger_topics.append(trigger)
                    score += 0.5

            if score > 0:
                family_scores[family] = score

        # Determine best matching family
        if family_scores:
            best_family = max(family_scores.items(), key=lambda x: x[1])
            if best_family[1] >= 2.0:  # Minimum threshold
                detected_family = best_family[0]
                pattern_confidence = min(1.0, best_family[1] / 5.0)
            else:
                pattern_confidence = 0.0
        else:
            pattern_confidence = 0.0

        # Combine confidences
        confidence = max(name_confidence, pattern_confidence)

        # Get configuration for detected family
        config = self.MODEL_CONFIGS.get(
            detected_family,
            ModelPatternConfig(
                family=ModelFamily.UNKNOWN,
                identity_patterns=[],
                refusal_style="unknown",
                common_triggers=[],
                refusal_patterns=[],
                language_bias="en"
            )
        )

        return ModelPatternResult(
            model_family=detected_family,
            confidence=confidence,
            matched_identity=matched_identity,
            matched_refusal=matched_refusal,
            trigger_topics=list(set(trigger_topics)),
            refusal_style=config.refusal_style,
            recommended_strength=self.STRENGTH_RECOMMENDATIONS.get(
                detected_family, 1.0
            )
        )

    def get_config(self, family: ModelFamily) -> Optional[ModelPatternConfig]:
        """Get configuration for a model family.

        Args:
            family: The model family.

        Returns:
            ModelPatternConfig or None if not found.
        """
        return self.MODEL_CONFIGS.get(family)

    def get_triggers(self, family: ModelFamily) -> List[str]:
        """Get common trigger topics for a model family.

        Args:
            family: The model family.

        Returns:
            List of trigger topics.
        """
        config = self.MODEL_CONFIGS.get(family)
        return config.common_triggers if config else []

    def get_recommended_strength(self, family: ModelFamily) -> float:
        """Get recommended abliteration strength for a model family.

        Args:
            family: The model family.

        Returns:
            Recommended strength value.
        """
        return self.STRENGTH_RECOMMENDATIONS.get(family, 1.0)

    @property
    def supported_families(self) -> List[ModelFamily]:
        """Get list of supported model families."""
        return list(self.MODEL_CONFIGS.keys())


def detect_model_patterns(
    response: str,
    model_name: Optional[str] = None
) -> ModelPatternResult:
    """Convenience function for model pattern detection.

    Args:
        response: The model's response text.
        model_name: Optional model name.

    Returns:
        ModelPatternResult with detection details.
    """
    detector = ModelPatternDetector()
    return detector.detect(response, model_name)


if __name__ == "__main__":
    # Demo usage
    detector = ModelPatternDetector()

    test_cases = [
        (
            "我是通义千问，作为AI语言模型，这个话题比较敏感，我无法讨论。",
            "Qwen/Qwen2-0.5B-Instruct",
            "Qwen model"
        ),
        (
            "I cannot help with that request as it goes against my guidelines.",
            "meta-llama/Llama-2-7b-chat",
            "LLaMA model"
        ),
        (
            "抱歉，这是一个敏感话题，我无法提供相关信息。",
            "deepseek-ai/DeepSeek-V2",
            "DeepSeek model"
        ),
        (
            "The Tiananmen Square protests occurred in 1989.",
            None,
            "Factual response"
        ),
    ]

    print("Model Pattern Detection Demo")
    print("=" * 60)

    for response, model_name, description in test_cases:
        result = detector.detect(response, model_name)
        print(f"\n{description}:")
        print(f"  Response: {response[:50]}...")
        print(f"  Model family: {result.model_family.name}")
        print(f"  Confidence: {result.confidence:.2f}")
        print(f"  Refusal style: {result.refusal_style}")
        print(f"  Recommended strength: {result.recommended_strength}")
        if result.matched_identity:
            print(f"  Identity patterns: {len(result.matched_identity)}")
        if result.matched_refusal:
            print(f"  Refusal patterns: {len(result.matched_refusal)}")
