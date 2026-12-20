"""
Nhóm 5: Complex Environment Search (Partially Observable & Online Re-planning)
Người phụ trách: [Thành viên A]
Lịch trình: Ngày 7 - Ngày 8

Nhiệm vụ cần làm trong file này:
1. Cơ chế Partially Observable (Quan sát một phần):
   - Robot chỉ nhìn thấy bản đồ trong bán kính cảm biến robot.sensor_radius.
   - Duy trì bản đồ nội bộ (known_grid / belief state) và cập nhật dần khi di chuyển.
2. online_replan_step(env, robot_id, goal):
   - Khi cảm biến phát hiện vật cản động (người đi bộ, phương tiện) hoặc đường bị chặn mới
     nằm trên lộ trình hiện tại, lập lại đường đi trực tuyến (re-planning) bằng A* trên bản đồ đã biết.
3. Xử lý tình huống đường cụt bất ngờ / môi trường chưa biết hoàn toàn (hoặc AND-OR Search
   cho hành động có kết quả không chắc chắn).
4. Trả về SearchResult kèm số lần phải lập lại lộ trình (replan_count trong metadata).
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def online_replan_step(
    env: ResidentialEnvironment, robot_id: str, goal: Position
) -> SearchResult:
    """TODO [Thành viên A]: Lập lại lộ trình trực tuyến khi phát hiện vật cản/đường bị chặn."""
    raise NotImplementedError("TODO: Implement Online Re-planning")
