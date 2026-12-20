"""Hàm heuristic dùng chung cho nhóm Informed Search (Greedy & A*)."""

from core.interfaces import Position


def manhattan_heuristic(a: Position, b: Position) -> float:
    """Khoảng cách Manhattan (admissible & consistent trên lưới 4 hướng có step_cost >= 1.0)."""
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))
