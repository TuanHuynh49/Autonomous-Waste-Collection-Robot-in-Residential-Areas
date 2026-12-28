"""
Nhóm 1 – Uninformed Search: Depth-First Search (DFS)
Người phụ trách: [Thành viên B - Duy]

Cài đặt DFS dạng lặp dùng Stack (LIFO) theo cấu trúc frontier / explored.
"""

import time

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def _reconstruct_path(current):
    """Lần ngược chuỗi (node, parent) để tạo đường đi [start, ..., goal]."""
    path = []
    while current is not None:
        node, parent = current
        path.append(node)
        current = parent
    return path[::-1]


def _path_cost(env, path):
    """Tính tổng chi phí bước đi dọc theo path[1:]."""
    total = 0.0
    for cell in path[1:]:
        total += env.step_cost(cell)
    return total


def dfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    [Thành viên B - Duy] Depth-First Search (dạng lặp dùng Stack LIFO).

    - Cấu trúc dữ liệu: frontier (list dạng stack lưu (node, parent)),
      frontier_set (set kiểm tra trùng nhanh), explored (set các ô đã duyệt).
    - Độ phức tạp: Thời gian O(V + E), Không gian O(V).
    """
    t0 = time.perf_counter()

    # Kiểm tra start / goal hợp lệ
    if not env.is_passable(start, include_dynamic=False) or not env.is_passable(
        goal, include_dynamic=False
    ):
        return SearchResult(
            algorithm="DFS",
            found=False,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    if start == goal:
        return SearchResult(
            algorithm="DFS",
            found=True,
            path=[start],
            visited_order=[start],
            path_cost=0.0,
            nodes_expanded=1,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    frontier = [(start, None)]
    frontier_set = {start}
    explored = set()
    visited_order = []

    while frontier:
        # DFS: lấy phần tử cuối cùng của Stack (LIFO)
        node, parent = frontier.pop()
        frontier_set.remove(node)
        explored.add(node)
        visited_order.append(node)

        # Sinh các ô kề theo 4 hướng chuẩn
        children = env.get_neighbors(node, include_dynamic=False)
        for child in reversed(children):
            # Goal Test
            if child == goal:
                visited_order.append(child)
                path = _reconstruct_path((child, (node, parent)))
                return SearchResult(
                    algorithm="DFS",
                    found=True,
                    path=path,
                    visited_order=visited_order,
                    path_cost=_path_cost(env, path),
                    nodes_expanded=len(visited_order),
                    runtime_ms=(time.perf_counter() - t0) * 1000.0,
                )

            # Kiểm tra trùng trong frontier và explored
            if child not in frontier_set and child not in explored:
                frontier.append((child, (node, parent)))
                frontier_set.add(child)

    return SearchResult(
        algorithm="DFS",
        found=False,
        visited_order=visited_order,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
    )
