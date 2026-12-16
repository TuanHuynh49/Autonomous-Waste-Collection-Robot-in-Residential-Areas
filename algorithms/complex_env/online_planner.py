"""Nhóm 5: Complex Environment Search (Online Re-planning, Partially Observable) - [Thành viên A]."""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def online_replan_step(
    env: ResidentialEnvironment, robot_id: str, goal: Position
) -> SearchResult:
    """TODO (Ngày 7-8): Lập lại lộ trình trực tuyến khi phát hiện vật cản/đường bị chặn."""
    raise NotImplementedError("TODO: Implement Online Re-planning")
