"""
Nhóm 5 – Complex Environment: Online Re-planning
Người phụ trách: [Thành viên A - Tuấn]

Ý tưởng (AIMA 4th Ed., Chương 4 - Online Search trong môi trường động):
- Robot không đi mù theo lộ trình cũ nếu phía trước xuất hiện vật cản mới (người đi bộ,
  phương tiện hoặc đường bị chặn tạm thời).
- Trước khi đi bước tiếp theo, robot kiểm tra lộ trình cũ có còn thông suốt không.
  Nếu bị chặn (hoặc chưa có lộ trình), robot lập lại đường đi mới né toàn bộ vật cản hiện tại.
"""

from collections import deque
import time

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def _find_path_avoiding_obstacles(env, start, goal):
    """Tìm đường ngắn nhất từ start đến goal có né cả tường lẫn vật cản động (include_dynamic=True)."""
    if not env.is_passable(start, include_dynamic=False):
        return False, [], []
    if not env.is_passable(goal, include_dynamic=True):
        return False, [], []
    if start == goal:
        return True, [start], [start]

    queue = deque([start])
    seen = {start}
    parent = {start: None}
    visited_order = []

    while len(queue) > 0:
        current = queue.popleft()
        visited_order.append(current)

        if current == goal:
            # Lần ngược từ goal về start để lấy đường đi
            path = []
            node = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return True, path, visited_order

        # include_dynamic=True để né người đi bộ, xe cộ và ô đường vừa bị chặn
        for nxt in env.get_neighbors(current, include_dynamic=True):
            if nxt not in seen:
                seen.add(nxt)
                parent[nxt] = current
                queue.append(nxt)

    return False, [], visited_order


def _is_path_still_clear(env, path):
    """Kiểm tra toàn bộ các ô phía trước trong lộ trình cũ có còn đi qua được không."""
    if not path or len(path) < 2:
        return False
    for cell in path[1:]:
        if not env.is_passable(cell, include_dynamic=True):
            return False
    return True


def online_replan_step(
    env: ResidentialEnvironment,
    robot_id: str,
    goal: Position,
    current_path=None,
) -> SearchResult:
    """
    [Thành viên A - Tuấn] Lập lại lộ trình trực tuyến (Online Re-planning).

    - Nếu current_path được truyền vào và vẫn thông suốt -> tiếp tục dùng lộ trình cũ (replan_count = 0).
    - Nếu chưa có lộ trình hoặc lộ trình cũ bị vật cản mới chặn -> lập lại đường mới (replan_count = 1).
    - Độ phức tạp mỗi lần lập lại: O(V + E).
    """
    t0 = time.perf_counter()

    if robot_id not in env.robots:
        raise KeyError(f"Unknown robot_id: {robot_id}")

    start = env.robots[robot_id].position

    # Nếu đã có lộ trình cũ bắt đầu từ vị trí hiện tại và vẫn thông suốt -> không cần tìm lại
    if current_path and current_path[0] == start and current_path[-1] == goal:
        if _is_path_still_clear(env, current_path):
            total_cost = 0.0
            for cell in current_path[1:]:
                total_cost += env.step_cost(cell)
            return SearchResult(
                algorithm="Online-Replanning",
                found=True,
                path=list(current_path),
                visited_order=[],
                path_cost=total_cost,
                nodes_expanded=0,
                runtime_ms=(time.perf_counter() - t0) * 1000.0,
                metadata={"replan_count": 0},
            )

    # Lộ trình cũ bị chặn hoặc chưa có -> lập lại đường đi mới
    found, path, visited_order = _find_path_avoiding_obstacles(env, start, goal)

    total_cost = 0.0
    if found:
        for cell in path[1:]:
            total_cost += env.step_cost(cell)

    return SearchResult(
        algorithm="Online-Replanning",
        found=found,
        path=path,
        visited_order=visited_order,
        path_cost=total_cost,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
        metadata={"replan_count": 1},
    )
