"""
Nhóm 1 – Uninformed Search: Breadth-First Search (BFS)
Người phụ trách: [Thành viên A - Tuấn]
"""

from collections import deque
import time
from typing import Dict, List, Optional, Set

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


def bfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    [Thành viên A - Tuấn] Breadth-First Search (Tìm kiếm theo chiều rộng).

    - Ý tưởng: Mở rộng từng lớp các ô kề từ gần đến xa bằng hàng đợi FIFO (deque).
      Không dùng heuristic và không xét trọng số chi phí nên đảm bảo tìm đường ít bước nhất.
    - Cấu trúc dữ liệu: collections.deque (frontier), set (seen), dict (parent).
    - Độ phức tạp: Thời gian O(V + E), Không gian O(V) với V = rows * cols, E <= 4V.
    """
    t0 = time.perf_counter()

    if not env.is_passable(start, include_dynamic=False) or not env.is_passable(
        goal, include_dynamic=False
    ):
        return SearchResult(
            algorithm="BFS",
            found=False,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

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

    frontier: deque = deque([start])
    seen: Set[Position] = {start}
    parent: Dict[Position, Optional[Position]] = {start: None}
    visited_order: List[Position] = []

    while frontier:
        current = frontier.popleft()
        visited_order.append(current)

        if current == goal:
            path = _reconstruct_path(parent, goal)
            cost = sum(env.step_cost(cell) for cell in path[1:])
            return SearchResult(
                algorithm="BFS",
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
                frontier.append(nxt)

    return SearchResult(
        algorithm="BFS",
        found=False,
        visited_order=visited_order,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
    )
