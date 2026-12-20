"""
Nhóm 6: Adversarial Search (Minimax, Alpha-Beta Pruning, Expectimax)
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 7 - Ngày 8

Nhiệm vụ cần làm trong file này:
1. Xây dựng hàm đánh giá trạng thái evaluate_state(env, robot_pos, goal, obstacle_positions):
   - Thưởng khi tiến gần mục tiêu (goal).
   - Phạt nặng khi va chạm hoặc quá gần tác nhân cản trở (người đi bộ / phương tiện).
   - Phạt khi đi vào khu vực nguy hiểm hoặc ngõ cụt.
2. choose_move_alpha_beta(env, robot_id, goal, depth=3):
   - Cài đặt Minimax + cắt tỉa Alpha-Beta (giả định tác nhân cản trở đi nước xấu nhất).
   - Trả về tọa độ bước đi kế tiếp an toàn nhất cho robot.
3. choose_move_expectimax(env, robot_id, goal, depth=3):
   - Cài đặt Expectimax (mô hình hóa tác nhân cản trở di chuyển ngẫu nhiên theo xác suất).
   - Phù hợp so sánh mức độ an toàn và hiệu quả với Alpha-Beta Pruning.
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position


def choose_move_alpha_beta(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """TODO [Thành viên B]: Chọn bước đi an toàn bằng Minimax + Alpha-Beta Pruning."""
    raise NotImplementedError("TODO: Implement Alpha-Beta Pruning")


def choose_move_expectimax(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """TODO [Thành viên B]: Chọn bước đi an toàn bằng Expectimax với tác nhân ngẫu nhiên."""
    raise NotImplementedError("TODO: Implement Expectimax")
