"""
Experiment metric utilities for face verification.

Metrics:
- Accuracy
- FAR: False Acceptance Rate
- FRR: False Rejection Rate
- Unknown rejection rate
"""


def calculate_accuracy(correct: int, total: int) -> float:
    if total == 0:
        return 0.0
    return correct / total


def calculate_far(false_accepts: int, unknown_trials: int) -> float:
    if unknown_trials == 0:
        return 0.0
    return false_accepts / unknown_trials


def calculate_frr(false_rejects: int, known_trials: int) -> float:
    if known_trials == 0:
        return 0.0
    return false_rejects / known_trials


def calculate_rejection_rate(rejected_unknowns: int, unknown_trials: int) -> float:
    if unknown_trials == 0:
        return 0.0
    return rejected_unknowns / unknown_trials
