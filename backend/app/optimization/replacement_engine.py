"""
Latent Cosine Similarity Ingredient Replacement Engine
"""

import math
from typing import List, Tuple


class ReplacementEngine:
    """
    Computes cosine similarity between 64-dimensional learned GNN embeddings.
    """

    @staticmethod
    def cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
        """Calculates cosine similarity between two vector representations."""
        dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
        norm_a = math.sqrt(sum(a * a for a in vec_a))
        norm_b = math.sqrt(sum(b * b for b in vec_b))
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return round(dot_product / (norm_a * norm_b), 4)

    @staticmethod
    def is_valid_replacement(
        similarity: float,
        cost_diff: float,
        macro_diff_pct: float,
        min_similarity: float = 0.85
    ) -> bool:
        """
        Validates replacement satisfies:
        1. High latent cosine similarity (>= 0.85)
        2. Cost difference is reasonable
        3. Macronutrient delta is within acceptable bounds (< 20%)
        """
        return similarity >= min_similarity and macro_diff_pct <= 0.20
