"""
Nhóm 2 – Informed Search: A* Search
Người phụ trách: [Thành viên B - Duy]

Cài đặt A* Search theo cấu trúc frontier (min-heap), frontier_g, explored_g và parent.
"""

import heapq
from itertools import count
import time

from algorithms.informed.heuristics import manhattan_heuristic
from core.config import DEFAULT_STEP_COST
from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def a_star(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    [Thành viên B - Duy] A* Search với f(n) = g(n) + h(n).

    - g(n): tổng chi phí thực tế theo env.step_cost (đường thường = 1.0, khu nguy hiểm = 5.0).
    - h(n): manhattan_heuristic(pos, goal) * DEFAULT_STEP_COST (admissible & consistent).
    - Cấu trúc dữ liệu: heapq frontier lưu (f, order, node, g), frontier_g, explored_g, parent.
    - Độ phức tạp: Thời gian O((V + E) log V), Không gian O(V).
    """
    t0 = time.perf_counter()

    if not env.is_passable(start, include_dynamic=False) or not env.is_passable(
        goal, include_dynamic=False
    ):
        return SearchResult(
            algorithm="A*",
            found=False,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    if start == goal:
        return SearchResult(
            algorithm="A*",
            found=True,
            path=[start],
            visited_order=[start],
            path_cost=0.0,
            nodes_expanded=1,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    frontier = []
    frontier_g = {}
    explored_g = {}
    parent = {}
    visited_order = []
    counter = count()

    start_g = 0.0
    start_h = manhattan_heuristic(start, goal) * DEFAULT_STEP_COST
    start_f = start_g + start_h

    frontier_g[start] = start_g
    parent[start] = None
    heapq.heappush(frontier, (start_f, next(counter), start, start_g))

    while frontier:
        fn, order, node, current_g = heapq.heappop(frontier)

        # Bỏ qua bản ghi cũ trong heap nếu đã có đường rẻ hơn tới node
        if frontier_g.get(node) != current_g:
            continue

        del frontier_g[node]
        visited_order.append(node)

        # Goal Test
        if node == goal:
            path = []
            current = node
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()

            return SearchResult(
                algorithm="A*",
                found=True,
                path=path,
                visited_order=visited_order,
                path_cost=current_g,
                nodes_expanded=len(visited_order),
                runtime_ms=(time.perf_counter() - t0) * 1000.0,
            )

        explored_g[node] = current_g

        # Mở rộng các ô kề
        for child in env.get_neighbors(node, include_dynamic=False):
            child_g = current_g + env.step_cost(child)
            child_h = manhattan_heuristic(child, goal) * DEFAULT_STEP_COST
            child_f = child_g + child_h

            if child in explored_g:
                if child_g >= explored_g[child]:
                    continue
                del explored_g[child]

            if child in frontier_g:
                if child_g >= frontier_g[child]:
                    continue

            frontier_g[child] = child_g
            parent[child] = node
            heapq.heappush(frontier, (child_f, next(counter), child, child_g))

    return SearchResult(
        algorithm="A*",
        found=False,
        visited_order=visited_order,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
    )
