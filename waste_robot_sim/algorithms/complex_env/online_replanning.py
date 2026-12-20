"""
Nhóm 5 – Complex Environment: Online Re-planning
Người phụ trách: [Thành viên A - Tuấn]
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def online_replan_step(
    env: ResidentialEnvironment, robot_id: str, goal: Position
) -> SearchResult:
    """
    TODO [Thành viên A - Tuấn]: Cài đặt Online Re-planning.
    - Khi xuất hiện vật cản động (người đi bộ, phương tiện) hoặc đường bị chặn trên lộ trình cũ,
      lập lại đường đi trực tuyến an toàn bằng A* (có tính vật cản động hiện tại).
    - Ghi nhận số lần lập lại lộ trình vào metadata["replan_count"].
    """
    raise NotImplementedError("TODO [A - Tuấn]: Implement Online Re-planning")
