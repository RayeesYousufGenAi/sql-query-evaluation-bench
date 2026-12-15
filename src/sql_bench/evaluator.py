"""In-memory SQLite execution evaluator for Text-to-SQL LLM outputs."""

from __future__ import annotations

import sqlite3


def evaluate_text_to_sql(schema_sql: str, seed_sql: str, predicted_sql: str, gold_sql: str) -> dict:
    upper = predicted_sql.strip().upper()
    if not upper.startswith("SELECT"):
        return {"passed": False, "reason": "Only SELECT queries are permitted"}
    conn = sqlite3.connect(":memory:")
    try:
        conn.executescript(schema_sql)
        conn.executescript(seed_sql)
        gold_rows = conn.execute(gold_sql).fetchall()
        pred_rows = conn.execute(predicted_sql).fetchall()
        return {
            "passed": pred_rows == gold_rows,
            "gold_count": len(gold_rows),
            "pred_count": len(pred_rows),
            "reason": "ok" if pred_rows == gold_rows else "Result mismatch",
        }
    except sqlite3.Error as exc:
        return {"passed": False, "reason": f"SQLiteError: {exc}"}
    finally:
        conn.close()
