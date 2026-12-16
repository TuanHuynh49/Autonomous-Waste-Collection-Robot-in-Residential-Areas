"""Nhóm 3: Local Search (Hill-Climbing, Simulated Annealing, Local Beam) - [Thành viên B]."""

from typing import List

from core.environment import ResidentialEnvironment
from core.interfaces import OptimizationResult


def hill_climbing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """TODO (Ngày 3): Cài đặt Hill-Climbing tối ưu thứ tự ghé các điểm rác."""
    raise NotImplementedError("TODO: Implement Hill-Climbing")


def simulated_annealing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """TODO (Ngày 4): Cài đặt Simulated Annealing tối ưu thứ tự thu gom."""
    raise NotImplementedError("TODO: Implement Simulated Annealing")


def local_beam_search(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str], beam_width: int = 3
) -> OptimizationResult:
    """TODO (Ngày 4): Cài đặt Local Beam Search (tùy chọn mở rộng)."""
    raise NotImplementedError("TODO: Implement Local Beam Search")
