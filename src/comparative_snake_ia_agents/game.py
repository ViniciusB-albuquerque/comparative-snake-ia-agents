"""Game environment used by the benchmarkable Snake agents."""

from __future__ import annotations

import random
from dataclasses import dataclass, field


GridPosition = tuple[int, int]


@dataclass
class SnakeGame:
    """Small Snake environment used by scripts, tests, and benchmarks."""

    width: int = 10
    height: int = 10
    snake: list[GridPosition] = field(init=False)
    food: GridPosition | None = field(init=False)
    score: int = field(init=False)
    done: bool = field(init=False)
    steps: int = field(init=False)

    def __post_init__(self) -> None:
        self.reset()

    def reset(self) -> dict[str, object]:
        self.snake = [(self.height // 2, self.width // 2)]
        self.food = self._place_food()
        self.score = 0
        self.done = False
        self.steps = 0
        return self.get_state()

    def _place_food(self) -> GridPosition | None:
        if len(self.snake) >= self.width * self.height:
            return None

        while True:
            food = (
                random.randint(0, self.height - 1),
                random.randint(0, self.width - 1),
            )
            if food not in self.snake:
                return food

    def get_state(self) -> dict[str, object]:
        return {"snake": list(self.snake), "food": self.food}

    def step(self, action: GridPosition) -> tuple[dict[str, object], int, bool]:
        if self.done:
            return self.get_state(), 0, True

        self.steps += 1
        head = self.snake[0]
        new_head = (head[0] + action[0], head[1] + action[1])

        if (
            new_head[0] < 0
            or new_head[0] >= self.height
            or new_head[1] < 0
            or new_head[1] >= self.width
            or new_head in self.snake[:-1]
        ):
            self.done = True
            return self.get_state(), -10, True

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.food = self._place_food()
            if self.food is None:
                self.done = True
        else:
            self.snake.pop()

        return self.get_state(), 0, self.done
