"""
Nhóm 6: Adversarial Search (2 thuật toán: Alpha-Beta Pruning & Expectimax)
Phân công:
- [Thành viên A - Tuấn]: choose_move_alpha_beta(env, robot_id, goal, depth=3)
- [Thành viên B - Duy]:  choose_move_expectimax(env, robot_id, goal, depth=3)
Lịch trình: Ngày 8

Lưu ý chung:
- Cả 2 thuật toán dùng chung hàm đánh giá trạng thái evaluate_state (khoảng cách đến goal,
  khoảng cách an toàn tới tác nhân cản trở, phạt va chạm / khu nguy hiểm).
- Trả về tọa độ Position bước đi kế tiếp an toàn nhất cho robot.
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position


def choose_move_alpha_beta(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """
    TODO [Thành viên A - Tuấn]: Chọn bước đi an toàn bằng Minimax + cắt tỉa Alpha-Beta.
    - Giả định tác nhân gây cản trở đi nước xấu nhất (tìm cách chặn robot).
    """
    raise NotImplementedError("TODO [A - Tuấn]: Implement Alpha-Beta Pruning")


def choose_move_expectimax(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """
    TODO [Thành viên B - Duy]: Chọn bước đi an toàn bằng Expectimax.
    - Mô hình hóa tác nhân gây cản trở di chuyển ngẫu nhiên theo xác suất đều (Chance node).
    """
    raise NotImplementedError("TODO [B - Duy]: Implement Expectimax")
