"""Benchmark helpers shared by notebooks and scripts."""

from __future__ import annotations

from comparative_snake_ia_agents.agents import (
    AStarAgent,
    BFSAgent,
    FloodFillAgent,
    GreedyAgent,
)
from comparative_snake_ia_agents.analysis import summarize_results
from comparative_snake_ia_agents.game import SnakeGame

AgentType = type[GreedyAgent] | type[BFSAgent] | type[AStarAgent] | type[FloodFillAgent]


def normalize_action(result: object) -> tuple[int, int]:
    if (
        isinstance(result, tuple)
        and len(result) == 2
        and isinstance(result[0], int)
        and isinstance(result[1], int)
    ):
        return result
    raise TypeError(f"Unsupported action format: {result!r}")


def run_episode(
    agent_class: AgentType,
    width: int = 10,
    height: int = 10,
    max_steps: int = 500,
) -> dict[str, float | str]:
    game = SnakeGame(width=width, height=height)
    agent = agent_class(game)
    state = game.reset()
    total_nodes = 0

    while not game.done and game.steps < max_steps:
        action = normalize_action(agent.get_action(state))
        total_nodes += agent.nodes
        state, _, _ = game.step(action)

    avg_nodes = total_nodes / game.steps if game.steps else 0.0
    return {
        "agent": agent.name,
        "score": float(game.score),
        "steps": float(game.steps),
        "nodes_per_step": avg_nodes,
    }


def benchmark_agents(
    agent_classes: list[AgentType] | None = None,
    episodes: int = 30,
    width: int = 10,
    height: int = 10,
    max_steps: int = 500,
) -> tuple[list[dict[str, float | str]], list[dict[str, float | str]]]:
    classes = agent_classes or [GreedyAgent, BFSAgent, AStarAgent, FloodFillAgent]
    results = []

    for agent_class in classes:
        for _ in range(episodes):
            results.append(
                run_episode(
                    agent_class=agent_class,
                    width=width,
                    height=height,
                    max_steps=max_steps,
                )
            )

    return results, summarize_results(results)
