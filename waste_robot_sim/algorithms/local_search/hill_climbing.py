"""
Nhóm 3 – Local Search: Hill-Climbing
Người phụ trách: [Thành viên A - Tuấn]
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
    - Lặp chọn lân cận có tổng chi phí thấp nhất cho đến khi không còn cải thiện (cực trị địa phương).
    """
    raise NotImplementedError("TODO [A - Tuấn]: Implement Hill-Climbing")
