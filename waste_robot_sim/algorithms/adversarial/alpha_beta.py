"""
Nhóm 6 – Adversarial Search: Minimax + Alpha-Beta Pruning
Người phụ trách: [Thành viên A - Tuấn]
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position


def choose_move_alpha_beta(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """
    TODO [Thành viên A - Tuấn]: Chọn bước đi an toàn bằng Minimax + cắt tỉa Alpha-Beta.
    - Giả định tác nhân gây cản trở đi nước xấu nhất (tìm cách chặn robot).
    - Trả về tọa độ bước đi kế tiếp an toàn nhất.
    """
    raise NotImplementedError("TODO [A - Tuấn]: Implement Alpha-Beta Pruning")
