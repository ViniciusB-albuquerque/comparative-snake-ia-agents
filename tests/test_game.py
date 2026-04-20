from comparative_snake_ia_agents.game import SnakeGame


def test_snake_eats_and_grows() -> None:
    game = SnakeGame(width=5, height=5)
    game.snake = [(2, 2)]
    game.food = (2, 3)

    _, reward, done = game.step((0, 1))

    assert reward == 0
    assert done is False
    assert game.score == 1
    assert len(game.snake) == 2
    assert game.snake[0] == (2, 3)


def test_snake_dies_on_wall_collision() -> None:
    game = SnakeGame(width=3, height=3)
    game.snake = [(0, 0)]
    game.food = (2, 2)

    _, reward, done = game.step((-1, 0))

    assert reward == -10
    assert done is True
    assert game.done is True
