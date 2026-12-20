"""
Nhóm 5: Complex Environment Search (2 thuật toán: Online Re-planning & Partially Observable)
Phân công:
- [Thành viên A - Tuấn]: online_replan_step(env, robot_id, goal)
- [Thành viên B - Duy]:  partially_observable_step(env, robot_id, goal, known_grid)
Lịch trình: Ngày 7
"""

from typing import List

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


def partially_observable_step(
    env: ResidentialEnvironment,
    robot_id: str,
    goal: Position,
    known_grid: List[List[int]],
) -> SearchResult:
    """
    TODO [Thành viên B - Duy]: Cài đặt Partially Observable Search.
    - Robot chỉ nhìn thấy các ô trong bán kính robot.sensor_radius và cập nhật dần vào known_grid.
    - Lập lộ trình trên bản đồ nội bộ known_grid (coi ô chưa biết là đi được cho tới khi quan sát thấy tường/vật cản).
    """
    raise NotImplementedError("TODO [B - Duy]: Implement Partially Observable Search")
