"""
Nhóm 2 – Informed Search: A* Search
Người phụ trách: [Thành viên B - Duy]
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def a_star(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    TODO [Thành viên B - Duy]: Cài đặt A* Search.
    - Dùng heapq ưu tiên theo f(n) = g(n) + h(n), trong đó g(n) cộng dồn từ env.step_cost(pos)
      (đường thường = 1.0, khu nguy hiểm = 5.0) và h(n) = manhattan_heuristic(pos, goal).
    - Đảm bảo tìm được đường có tổng chi phí tối ưu và mở rộng ít node hơn BFS.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement A* Search")
