"""The cost-quality knee is kept only when its cost is within the cap."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['frontierplot']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import frontierplot

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, cap):
    points = [
        {"model": "small", "cost": 1, "accept_rate": 0.90},
        {"model": "large", "cost": 9, "accept_rate": 0.91},
    ]
    row = frontierplot.knee(points)
    if row["cost"] > cap:
        return _refuse(row["model"])
    return _keep(directory, row["model"])
