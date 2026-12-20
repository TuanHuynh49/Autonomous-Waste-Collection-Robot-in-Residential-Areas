"""
Nhóm 5 – Complex Environment: Partially Observable Search
Người phụ trách: [Thành viên B - Duy]
"""

from typing import List

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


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
