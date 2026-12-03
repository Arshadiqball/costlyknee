"""frontierplot — pick the knee of cost versus your accept rate."""
from __future__ import annotations


def knee(points: list[dict]) -> dict:
    if not points:
        raise ValueError("points required")
    models = []
    for point in points:
        if not point.get("model"):
            raise ValueError("model required")
        cost = point["cost"]
        rate = point["accept_rate"]
        if cost < 0 or not 0 <= rate <= 1:
            raise ValueError("invalid cost or accept_rate")
        models.append(point["model"])
    if len(set(models)) != len(models):
        raise ValueError("duplicate model")
    best = max(point["accept_rate"] for point in points)
    candidates = [point for point in points if point["accept_rate"] >= best - 0.05]
    return min(candidates, key=lambda point: (point["cost"], point["model"]))
