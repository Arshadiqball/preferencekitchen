"""preferencekitchen — the edit you already made is the preference pair."""
from __future__ import annotations

import json
from pathlib import Path


def on_edit(path: Path, task: str, draft: str, final: str) -> dict:
    if not task.strip() or not draft.strip() or not final.strip():
        raise ValueError("task, draft, and final required")
    if draft == final:
        raise ValueError("no edit")
    row = {"task": task.strip(), "draft": draft, "chosen": final}
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row) + "\n")
    return row
