"""
pareto_frontier.py — Pareto frontier analysis for mixed quantization.

Identifies Pareto-optimal configurations and perplexity-matched pairs
with divergent EPI values.

Status: Skeleton — awaiting measurement data.

Author: Francisco Abner, YOSO-YAi LLC
License: MIT
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class QuantResult:
    """Result for a single quantization configuration."""
    config_id: str
    is_uniform: bool
    early_quant: str
    middle_quant: str
    late_quant: str
    file_size_gb: float
    perplexity: float
    joules_per_token: float
    accuracy: float
    epi: float
    tokens_per_second: float
    avg_watts: float


def find_pareto_optimal(results: list[QuantResult]) -> list[QuantResult]:
    """
    Find Pareto-optimal configurations.

    Optimal = higher accuracy AND lower J/token.
    A config is dominated if another config is both more accurate
    and cheaper in energy.
    """
    pareto = []
    for r in results:
        dominated = False
        for other in results:
            if (other.accuracy > r.accuracy and
                other.joules_per_token < r.joules_per_token):
                dominated = True
                break
        if not dominated:
            pareto.append(r)
    return sorted(pareto, key=lambda r: r.accuracy)


def find_perplexity_matched_pairs(
    results: list[QuantResult],
    tolerance: float = 0.1,
) -> list[tuple[QuantResult, QuantResult]]:
    """
    Find pairs of configs with near-identical perplexity but different EPI.

    Args:
        results: All quantization results.
        tolerance: Maximum perplexity difference to consider "matched".

    Returns:
        List of (config_a, config_b) pairs sorted by EPI divergence.
    """
    pairs = []
    for i, a in enumerate(results):
        for b in results[i + 1:]:
            if abs(a.perplexity - b.perplexity) <= tolerance:
                epi_divergence = abs(a.epi - b.epi)
                if epi_divergence > 0.01:  # Non-trivial difference
                    pairs.append((a, b) if a.epi < b.epi else (b, a))

    # Sort by EPI divergence (largest first — most interesting)
    pairs.sort(key=lambda p: abs(p[0].epi - p[1].epi), reverse=True)
    return pairs


def classify_pareto_configs(
    pareto: list[QuantResult],
) -> dict[str, list[QuantResult]]:
    """
    Classify Pareto-optimal configs by type.

    Returns:
        Dict with keys: "uniform_only", "mixed_only", "both"
    """
    uniform = [r for r in pareto if r.is_uniform]
    mixed = [r for r in pareto if not r.is_uniform]
    return {
        "uniform_only": uniform,
        "mixed_only": mixed,
        "mixed_on_frontier": len(mixed) > 0,
        "total_pareto": len(pareto),
    }


if __name__ == "__main__":
    print("pareto_frontier.py")
    print("Status: Skeleton — awaiting measurement data (May 2026)")
