"""
Nhóm 6 – Adversarial Search: Expectimax
Người phụ trách: [Thành viên B - Duy]
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position


def choose_move_expectimax(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """
    TODO [Thành viên B - Duy]: Chọn bước đi an toàn bằng Expectimax.
    - Mô hình hóa tác nhân gây cản trở di chuyển ngẫu nhiên theo xác suất đều (Chance node).
    - Trả về tọa độ bước đi kế tiếp an toàn nhất.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement Expectimax")
