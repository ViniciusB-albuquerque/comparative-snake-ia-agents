from comparative_snake_ia_agents.agents import FloodFillAgent, GreedyAgent, flood_fill_area
from comparative_snake_ia_agents.game import SnakeGame


def test_greedy_moves_towards_food_when_path_is_open() -> None:
    game = SnakeGame(width=5, height=5)
    game.snake = [(2, 2)]
    game.food = (2, 4)
    agent = GreedyAgent(game)

    action = agent.get_action(game.get_state())

    assert action == (0, 1)
    assert agent.nodes == 4


def test_flood_fill_counts_reachable_cells() -> None:
    area, expansions, visited = flood_fill_area(
        start=(0, 0),
        obstacles={(1, 1)},
        width=3,
        height=3,
    )

    assert area == 8
    assert expansions == 8
    assert (1, 1) not in visited


def test_flood_fill_agent_avoids_immediate_body_collision() -> None:
    game = SnakeGame(width=4, height=4)
    game.snake = [(1, 1), (1, 2), (2, 2)]
    game.food = (1, 3)
    agent = FloodFillAgent(game)

    action = agent.get_action(game.get_state())

    assert action != (0, 1)
