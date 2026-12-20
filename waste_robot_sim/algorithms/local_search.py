"""
Nhóm 3: Local Search (2 thuật toán: Hill-Climbing & Simulated Annealing)
Phân công:
- [Thành viên A - Tuấn]: hill_climbing(env, robot_id, trash_ids)
- [Thành viên B - Duy]:  simulated_annealing(env, robot_id, trash_ids)
Lịch trình: Ngày 5

Lưu ý chung:
- Cả 2 hàm tối ưu thứ tự ghé thăm danh sách trash_ids để giảm tổng chi phí di chuyển
  (dùng a_star từ algorithms/informed.py để tính chi phí thực tế giữa các điểm).
- Trả về OptimizationResult(algorithm, visit_order, total_cost, iterations, runtime_ms).
"""

from typing import List

from core.environment import ResidentialEnvironment
from core.interfaces import OptimizationResult


def hill_climbing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """
    TODO [Thành viên A - Tuấn]: Cài đặt Hill-Climbing tối ưu thứ tự ghé thăm điểm rác.
    - Sinh lân cận bằng phép hoán đổi (swap) hoặc 2-opt trên danh sách trash_ids.
    - Lặp chọn lân cận tốt nhất cho đến khi không còn cải thiện (cực trị địa phương).
    """
    raise NotImplementedError("TODO [A - Tuấn]: Implement Hill-Climbing")


def simulated_annealing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """
    TODO [Thành viên B - Duy]: Cài đặt Simulated Annealing tối ưu thứ tự thu gom.
    - Dùng nhiệt độ T giảm dần (cooling_rate) và xác suất chấp nhận exp(-delta / T)
      để thoát cực trị địa phương tốt hơn Hill-Climbing.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement Simulated Annealing")
