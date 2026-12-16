"""Nhóm 2: Informed Search (Greedy Best-First, A*) - [Thành viên A]."""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def manhattan_heuristic(a: Position, b: Position) -> float:
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))


def greedy_best_first(
    env: ResidentialEnvironment, start: Position, goal: Position
) -> SearchResult:
    """TODO (Ngày 4): Cài đặt Greedy Best-First Search."""
    raise NotImplementedError("TODO: Implement Greedy Best-First Search")


def a_star(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """TODO (Ngày 4): Cài đặt A* Search với hàm heuristic."""
    raise NotImplementedError("TODO: Implement A* Search")
