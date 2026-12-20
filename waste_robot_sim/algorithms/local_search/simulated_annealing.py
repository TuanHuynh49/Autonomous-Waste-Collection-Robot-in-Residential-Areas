"""
Nhóm 3 – Local Search: Simulated Annealing
Người phụ trách: [Thành viên B - Duy]
"""

from typing import List

from core.environment import ResidentialEnvironment
from core.interfaces import OptimizationResult


def simulated_annealing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """
    TODO [Thành viên B - Duy]: Cài đặt Simulated Annealing tối ưu thứ tự thu gom.
    - Dùng nhiệt độ T giảm dần (cooling_rate) và xác suất chấp nhận exp(-delta / T)
      để thoát cực trị địa phương tốt hơn Hill-Climbing.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement Simulated Annealing")
