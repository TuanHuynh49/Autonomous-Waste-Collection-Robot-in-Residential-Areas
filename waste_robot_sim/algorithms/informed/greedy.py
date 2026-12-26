"""
Nhóm 2 – Informed Search: Greedy Best-First Search
Người phụ trách: [Thành viên A - Tuấn]

Bám sát mã giả chuẩn trong Russell & Norvig (2020),
Artificial Intelligence: A Modern Approach (4th ed.), Section 3.5.1 (Best-First Search với f(n) = h(n)).
"""

import heapq
import time

from algorithms.informed.heuristics import manhattan_heuristic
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


def greedy_best_first(
    env: ResidentialEnvironment, start: Position, goal: Position
) -> SearchResult:
    """
    [Thành viên A - Tuấn] Greedy Best-First Search (AIMA 4th Ed., Section 3.5.1).

    - Ý tưởng: Dùng hàng đợi ưu tiên (heapq) chọn ô có f(n) = h(n) nhỏ nhất (gần đích nhất
      theo khoảng cách Manhattan), bỏ qua chi phí đã đi g(n).
    - Cấu trúc dữ liệu: heapq chứa (h_cost, counter, pos), set (reached), dict (parent).
    - Độ phức tạp: Thời gian O((V + E) log V), Không gian O(V).
    """
    t0 = time.perf_counter()

    # Kiểm tra đầu vào
    if not env.is_passable(start, include_dynamic=False) or not env.is_passable(
        goal, include_dynamic=False
    ):
        return SearchResult(
            algorithm="Greedy",
            found=False,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    if start == goal:
        return SearchResult(
            algorithm="Greedy",
            found=True,
            path=[start],
            visited_order=[start],
            path_cost=0.0,
            nodes_expanded=1,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    counter = 0
    h_start = manhattan_heuristic(start, goal)
    frontier = [(h_start, counter, start)]  # Min-heap ưu tiên theo h(n)
    reached = {start}
    parent = {start: None}
    visited_order = []

    while len(frontier) > 0:
        _, _, current = heapq.heappop(frontier)
        visited_order.append(current)

        if current == goal:
            path = _reconstruct_path(parent, goal)
            return SearchResult(
                algorithm="Greedy",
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
                counter += 1
                h_nxt = manhattan_heuristic(nxt, goal)
                heapq.heappush(frontier, (h_nxt, counter, nxt))

    return SearchResult(
        algorithm="Greedy",
        found=False,
        visited_order=visited_order,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
    )
