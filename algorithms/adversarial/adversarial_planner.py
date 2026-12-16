"""Nhóm 6: Adversarial Search (Minimax, Alpha-Beta Pruning, Expectimax) - [Thành viên B]."""

from core.environment import ResidentialEnvironment
from core.interfaces import Position


def choose_move_alpha_beta(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """TODO (Ngày 7): Chọn bước đi an toàn bằng Minimax + Alpha-Beta Pruning."""
    raise NotImplementedError("TODO: Implement Alpha-Beta Pruning")


def choose_move_expectimax(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """TODO (Ngày 8): Chọn bước đi an toàn bằng Expectimax với tác nhân cản trở ngẫu nhiên."""
    raise NotImplementedError("TODO: Implement Expectimax")
