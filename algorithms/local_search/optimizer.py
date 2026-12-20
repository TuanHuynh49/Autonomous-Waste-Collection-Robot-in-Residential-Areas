"""
Nhóm 3: Local Search (Hill-Climbing, Simulated Annealing, Local Beam Search)
Người phụ trách: [Thành viên A]
Lịch trình: Ngày 4 - Ngày 5

Nhiệm vụ cần làm trong file này:
1. Xây dựng hàm tính tổng chi phí cho 1 thứ tự ghé thăm danh sách trash_ids
   (gọi A* từ algorithms/informed/search.py để tính khoảng cách/chi phí thực tế).
2. hill_climbing(env, robot_id, trash_ids):
   - Sinh trạng thái lân cận bằng phép hoán đổi (swap) hoặc 2-opt trên thứ tự điểm rác.
   - Chọn trạng thái cải thiện tốt nhất cho tới khi đạt cực trị địa phương.
3. simulated_annealing(env, robot_id, trash_ids):
   - Thiết kế lịch giảm nhiệt (temperature, cooling_rate) để có xác suất chấp nhận
     trạng thái xấu hơn nhằm thoát cực trị địa phương.
4. local_beam_search(env, robot_id, trash_ids, beam_width=3):
   - Duy trì song song k trạng thái tốt nhất qua từng vòng lặp (mở rộng để so sánh).
5. Trả về OptimizationResult (visit_order, total_cost, iterations, runtime_ms).
"""

from typing import List

from core.environment import ResidentialEnvironment
from core.interfaces import OptimizationResult


def hill_climbing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """TODO [Thành viên A]: Cài đặt Hill-Climbing tối ưu thứ tự ghé các điểm rác."""
    raise NotImplementedError("TODO: Implement Hill-Climbing")


def simulated_annealing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """TODO [Thành viên A]: Cài đặt Simulated Annealing tối ưu thứ tự thu gom."""
    raise NotImplementedError("TODO: Implement Simulated Annealing")


def local_beam_search(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str], beam_width: int = 3
) -> OptimizationResult:
    """TODO [Thành viên A]: Cài đặt Local Beam Search (mở rộng so sánh)."""
    raise NotImplementedError("TODO: Implement Local Beam Search")
