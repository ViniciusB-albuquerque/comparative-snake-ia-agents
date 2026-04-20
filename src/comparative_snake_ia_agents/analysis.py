"""Small analysis helpers for benchmark output."""

from __future__ import annotations

from statistics import mean


def summarize_results(results: list[dict[str, float | str]]) -> list[dict[str, float | str]]:
    grouped: dict[str, list[dict[str, float | str]]] = {}
    for row in results:
        grouped.setdefault(str(row["agent"]), []).append(row)

    summary = []
    for agent_name, rows in grouped.items():
        summary.append(
            {
                "agent": agent_name,
                "avg_score": mean(float(row["score"]) for row in rows),
                "avg_nodes_per_step": mean(float(row["nodes_per_step"]) for row in rows),
                "episodes": len(rows),
            }
        )

    return sorted(summary, key=lambda item: str(item["agent"]))
