"""Console entry point for the benchmark."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from comparative_snake_ia_agents.benchmark import benchmark_agents


def main() -> None:
    _, summary = benchmark_agents()
    print("Benchmark summary")
    for row in summary:
        print(
            f"{row['agent']}: avg_score={row['avg_score']:.2f}, "
            f"avg_nodes_per_step={row['avg_nodes_per_step']:.2f}, "
            f"episodes={row['episodes']}"
        )


if __name__ == "__main__":
    main()
