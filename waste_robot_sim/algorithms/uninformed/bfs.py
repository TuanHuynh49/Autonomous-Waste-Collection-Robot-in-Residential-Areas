"""
Nhóm 1 – Uninformed Search: Breadth-First Search (BFS)
Người phụ trách: [Thành viên A - Tuấn]

Bám sát mã giả chuẩn trong Russell & Norvig (2020),
Artificial Intelligence: A Modern Approach (4th ed.), Figure 3.9 (BREADTH-FIRST-SEARCH).
"""

from collections import deque
import time

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def _reconstruct_path(parent, goal):
    """Lần ngược từ goal về start theo bảng parent để tạo lộ trình [start, ..., goal]."""
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path


def _calculate_path_cost(env, path):
    """Cộng tổng chi phí bước đi từ ô thứ 2 đến đích."""
    total_cost = 0.0
    for cell in path[1:]:
        total_cost += env.step_cost(cell)
    return total_cost


def bfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    [Thành viên A - Tuấn] Breadth-First Search (AIMA 4th Ed., Figure 3.9).

    - Ý tưởng: Mở rộng từng lớp các ô kề từ gần đến xa bằng hàng đợi FIFO (deque).
      Không dùng heuristic và không xét trọng số chi phí nên đảm bảo tìm đường ít bước nhất.
    - Cấu trúc dữ liệu: deque (frontier), set (reached), dict (parent).
    - Độ phức tạp: Thời gian O(V + E), Không gian O(V).
    """
    t0 = time.perf_counter()

    # Kiểm tra đầu vào: start hoặc goal là tường / ngoài biên
    if not env.is_passable(start, include_dynamic=False) or not env.is_passable(
        goal, include_dynamic=False
    ):
        return SearchResult(
            algorithm="BFS",
            found=False,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    # Trường hợp start trùng goal
    if start == goal:
        return SearchResult(
            algorithm="BFS",
            found=True,
            path=[start],
            visited_order=[start],
            path_cost=0.0,
            nodes_expanded=1,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    frontier = deque([start])   # Hàng đợi FIFO
    reached = {start}           # Tập các ô đã phát hiện để tránh đi lặp
    parent = {start: None}      # Lưu ô cha để lần ngược đường đi
    visited_order = []          # Thứ tự các ô đã mở rộng (để GUI vẽ sóng duyệt)

    while len(frontier) > 0:
        current = frontier.popleft()
        visited_order.append(current)

        if current == goal:
            path = _reconstruct_path(parent, goal)
            return SearchResult(
                algorithm="BFS",
                found=True,
                path=path,
                visited_order=visited_order,
                path_cost=_calculate_path_cost(env, path),
                nodes_expanded=len(visited_order),
                runtime_ms=(time.perf_counter() - t0) * 1000.0,
            )

        for nxt in env.get_neighbors(current, include_dynamic=False):
            if nxt not in reached:
                reached.add(nxt)
                parent[nxt] = current
                frontier.append(nxt)

    # Không tìm thấy đường đi
    return SearchResult(
        algorithm="BFS",
        found=False,
        visited_order=visited_order,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
    )
