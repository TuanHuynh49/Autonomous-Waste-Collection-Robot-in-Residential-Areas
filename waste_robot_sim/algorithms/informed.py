"""
Nhóm 2: Informed Search (2 thuật toán: Greedy Best-First & A*)
Phân công:
- [Thành viên A - Tuấn]: greedy_best_first(env, start, goal)
- [Thành viên B - Duy]:  manhattan_heuristic(a, b) & a_star(env, start, goal)
Lịch trình: Ngày 4
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def manhattan_heuristic(a: Position, b: Position) -> float:
    """[Thành viên B - Duy] Khoảng cách Manhattan (admissible trên lưới 4 hướng có step_cost >= 1.0)."""
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))


def greedy_best_first(
    env: ResidentialEnvironment, start: Position, goal: Position
) -> SearchResult:
    """
    TODO [Thành viên A - Tuấn]: Cài đặt Greedy Best-First Search.
    - Dùng heapq ưu tiên theo h(n) = manhattan_heuristic(pos, goal).
    - Trả về SearchResult đầy đủ để so sánh với A* và BFS.
    """
    raise NotImplementedError("TODO [A - Tuấn]: Implement Greedy Best-First Search")


def a_star(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    TODO [Thành viên B - Duy]: Cài đặt A* Search.
    - Dùng heapq ưu tiên theo f(n) = g(n) + h(n), trong đó g(n) cộng dồn từ env.step_cost(pos)
      (đường thường = 1.0, khu nguy hiểm = 5.0) và h(n) = manhattan_heuristic(pos, goal).
    - Đảm bảo tìm được đường có tổng chi phí tối ưu và mở rộng ít node hơn BFS.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement A* Search")
