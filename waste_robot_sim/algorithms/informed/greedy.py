"""
Nhóm 2 – Informed Search: Greedy Best-First Search
Người phụ trách: [Thành viên A - Tuấn]
"""

import heapq
import time
from typing import Dict, List, Optional, Set, Tuple

from algorithms.informed.heuristics import manhattan_heuristic
from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def _reconstruct_path(
    parent: Dict[Position, Optional[Position]], goal: Position
) -> List[Position]:
    """Lần ngược từ goal về start theo bảng parent để tạo lộ trình [start, ..., goal]."""
    path: List[Position] = []
    cur: Optional[Position] = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path


def greedy_best_first(
    env: ResidentialEnvironment, start: Position, goal: Position
) -> SearchResult:
    """
    [Thành viên A - Tuấn] Greedy Best-First Search (Tìm kiếm tham lam ưu tiên tốt nhất).

    - Ý tưởng: Luôn chọn mở rộng ô có giá trị heuristic h(n) nhỏ nhất (gần đích nhất theo
      khoảng cách Manhattan), bỏ qua chi phí đã đi g(n). Nhanh trên bản đồ thoáng nhưng
      không đảm bảo tối ưu tổng chi phí (có thể đâm qua khu nguy hiểm hoặc đi đường vòng).
    - Cấu trúc dữ liệu: heapq min-heap chứa (h_cost, counter, pos), set (seen), dict (parent).
    - Độ phức tạp: Thời gian O((V + E) log V) trong trường hợp xấu nhất, Không gian O(V).
    """
    t0 = time.perf_counter()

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
    frontier: List[Tuple[float, int, Position]] = [
        (manhattan_heuristic(start, goal), counter, start)
    ]
    seen: Set[Position] = {start}
    parent: Dict[Position, Optional[Position]] = {start: None}
    visited_order: List[Position] = []

    while frontier:
        _, _, current = heapq.heappop(frontier)
        visited_order.append(current)

        if current == goal:
            path = _reconstruct_path(parent, goal)
            cost = sum(env.step_cost(cell) for cell in path[1:])
            return SearchResult(
                algorithm="Greedy",
                found=True,
                path=path,
                visited_order=visited_order,
                path_cost=cost,
                nodes_expanded=len(visited_order),
                runtime_ms=(time.perf_counter() - t0) * 1000.0,
            )

        for nxt in env.get_neighbors(current, include_dynamic=False):
            if nxt not in seen:
                seen.add(nxt)
                parent[nxt] = current
                counter += 1
                heapq.heappush(
                    frontier, (manhattan_heuristic(nxt, goal), counter, nxt)
                )

    return SearchResult(
        algorithm="Greedy",
        found=False,
        visited_order=visited_order,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
    )
