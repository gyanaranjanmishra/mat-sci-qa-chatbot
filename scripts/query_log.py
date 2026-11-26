"""Append-only JSONL query log (Phase 8).

One line per ask() call: route, retrieved chunks (source/section/score + a short preview),
every validation attempt with its error, final answer/sources, retry count, fallback flag,
and per-node timings. JSONL rather than SQLite so it's greppable, diffable and loads
straight into pandas (pd.read_json(path, lines=True)).
"""
import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_LOG_PATH = Path(
    os.environ.get(
        "MATSCI_QUERY_LOG",
        "/home/gyana/Claude/Mat_Sci_PDF_chat_bot/logs/queries.jsonl",
    )
)

PREVIEW_CHARS = 200


def summarize_chunks(chunks: list[dict]) -> list[dict]:
    return [
        {
            "rank": i + 1,
            "source": c.get("source"),
            "section": c.get("section"),
            "type": c.get("type"),
            "score": round(float(c.get("score", 0.0)), 4),
            "preview": (c.get("content") or "")[:PREVIEW_CHARS],
        }
        for i, c in enumerate(chunks)
    ]


def new_record(question: str, tags: dict | None = None) -> dict:
    return {
        "id": uuid.uuid4().hex[:12],
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "question": question,
        "tags": tags or {},
    }


def write_record(record: dict, path: Path | str | None = None) -> None:
    path = Path(path) if path else DEFAULT_LOG_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_log(path: Path | str | None = None) -> list[dict]:
    path = Path(path) if path else DEFAULT_LOG_PATH
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]
