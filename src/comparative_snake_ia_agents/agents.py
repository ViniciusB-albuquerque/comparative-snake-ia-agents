"""Deterministic agent implementations extracted from the notebook."""

from __future__ import annotations

import heapq
from collections import deque
from typing import Iterable

from comparative_snake_ia_agents.game import GridPosition, SnakeGame

MOVES: tuple[GridPosition, ...] = ((0, 1), (0, -1), (1, 0), (-1, 0))


def flood_fill_area(
    start: GridPosition,
    obstacles: Iterable[GridPosition],
    width: int,
    height: int,
    stop_at_cells: int | None = None,
) -> tuple[int, int, set[GridPosition]]:
    """Return reachable area size, expansion count, and visited cells."""

    queue = deque([start])
    blocked = set(obstacles)
    visited = {start}
    expansions = 0

    while queue:
        current = queue.popleft()
        expansions += 1

        if stop_at_cells is not None and len(visited) >= stop_at_cells:
            return len(visited), expansions, visited

        for move_row, move_col in MOVES:
            neighbor = (current[0] + move_row, current[1] + move_col)
            if (
                0 <= neighbor[0] < height
                and 0 <= neighbor[1] < width
                and neighbor not in blocked
                and neighbor not in visited
            ):
                visited.add(neighbor)
                queue.append(neighbor)

    return len(visited), expansions, visited


class GreedyAgent:
    def __init__(self, game: SnakeGame) -> None:
        self.game = game
        self.name = "Guloso"
        self.nodes = 0

    def get_action(self, state: dict[str, object]) -> GridPosition:
        self.nodes = len(MOVES)
        snake = state["snake"]
        food = state["food"]
        head = snake[0]

        if food is None:
            return MOVES[0]

        best_move = None
        best_distance = float("inf")
        for move in MOVES:
            neighbor = (head[0] + move[0], head[1] + move[1])
            if (
                0 <= neighbor[0] < self.game.height
                and 0 <= neighbor[1] < self.game.width
                and neighbor not in snake[:-1]
            ):
                distance = abs(neighbor[0] - food[0]) + abs(neighbor[1] - food[1])
                if distance < best_distance:
                    best_distance = distance
                    best_move = move

        return best_move or MOVES[0]


class BFSAgent:
    def __init__(self, game: SnakeGame) -> None:
        self.game = game
        self.name = "BFS"
        self.nodes = 0

    def get_action(self, state: dict[str, object]) -> GridPosition:
        self.nodes = 0
        snake = state["snake"]
        start = snake[0]
        goal = state["food"]

        if goal is None:
            return MOVES[0]

        queue = deque([start])
        visited = {start}
        parents: dict[GridPosition, GridPosition] = {}

        while queue:
            self.nodes += 1
            current = queue.popleft()

            if current == goal:
                path = []
                while current != start:
                    path.append(current)
                    current = parents[current]
                return (
                    (path[-1][0] - start[0], path[-1][1] - start[1])
                    if path
                    else MOVES[0]
                )

            for move in MOVES:
                neighbor = (current[0] + move[0], current[1] + move[1])
                if (
                    0 <= neighbor[0] < self.game.height
                    and 0 <= neighbor[1] < self.game.width
                    and neighbor not in visited
                    and neighbor not in snake[:-1]
                ):
                    visited.add(neighbor)
                    parents[neighbor] = current
                    queue.append(neighbor)

        return MOVES[0]


class AStarAgent:
    def __init__(self, game: SnakeGame) -> None:
        self.game = game
        self.name = "A*"
        self.nodes = 0

    @staticmethod
    def heuristic(a: GridPosition, b: GridPosition) -> int:
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def get_action(self, state: dict[str, object]) -> GridPosition:
        self.nodes = 0
        snake = state["snake"]
        start = snake[0]
        goal = state["food"]

        if goal is None:
            return MOVES[0]

        queue: list[tuple[int, int, GridPosition]] = [(0, 0, start)]
        visited = {start}
        parents: dict[GridPosition, GridPosition] = {}

        while queue:
            self.nodes += 1
            _, cost, current = heapq.heappop(queue)

            if current == goal:
                path = []
                while current != start:
                    path.append(current)
                    current = parents[current]
                return (
                    (path[-1][0] - start[0], path[-1][1] - start[1])
                    if path
                    else MOVES[0]
                )

            for move in MOVES:
                neighbor = (current[0] + move[0], current[1] + move[1])
                if (
                    0 <= neighbor[0] < self.game.height
                    and 0 <= neighbor[1] < self.game.width
                    and neighbor not in visited
                    and neighbor not in snake[:-1]
                ):
                    visited.add(neighbor)
                    parents[neighbor] = current
                    priority = cost + 1 + self.heuristic(neighbor, goal)
                    heapq.heappush(queue, (priority, cost + 1, neighbor))

        return MOVES[0]


class FloodFillAgent:
    def __init__(self, game: SnakeGame, safe_margin: int = 2) -> None:
        self.game = game
        self.name = "FloodFill (Objetivo)"
        self.nodes = 0
        self.safe_margin = safe_margin

    def get_action(self, state: dict[str, object]) -> GridPosition:
        snake = state["snake"]
        food = state["food"]
        head = snake[0]
        self.nodes = 0

        safe_best = None
        unsafe_best = None

        for move in MOVES:
            new_head = (head[0] + move[0], head[1] + move[1])

            if not (0 <= new_head[0] < self.game.height and 0 <= new_head[1] < self.game.width):
                continue
            if new_head in snake[:-1]:
                continue

            eats = food is not None and new_head == food
            if eats:
                new_snake = [new_head] + snake
                obstacles = set(new_snake)
            else:
                new_snake = [new_head] + snake[:-1]
                obstacles = set(new_snake[:-1])

            obstacles.discard(new_head)

            required_area = len(new_snake) + self.safe_margin
            area, expansions, _ = flood_fill_area(
                new_head,
                obstacles,
                self.game.width,
                self.game.height,
                stop_at_cells=required_area,
            )
            self.nodes += expansions

            is_safe = area >= len(new_snake)
            distance = (
                abs(new_head[0] - food[0]) + abs(new_head[1] - food[1])
                if food is not None
                else 0
            )
            candidate = (1 if eats else 0, -distance, area, move)

            if is_safe:
                if safe_best is None or candidate > safe_best:
                    safe_best = candidate
            elif unsafe_best is None or candidate > unsafe_best:
                unsafe_best = candidate

        chosen = safe_best or unsafe_best
        return chosen[3] if chosen is not None else MOVES[0]
