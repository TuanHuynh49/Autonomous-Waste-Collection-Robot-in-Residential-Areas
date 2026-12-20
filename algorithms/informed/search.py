"""
Nhóm 2: Informed Search (Greedy Best-First Search, A*)
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 3 (Feature 001 - Phase 5)

Nhiệm vụ cần làm trong file này:
1. manhattan_heuristic(a, b):
   - Tính h(n) = (|r1 - r2| + |c1 - c2|) * DEFAULT_STEP_COST.
   - Đảm bảo tính admissible & consistent trên lưới 4 hướng (chi phí mỗi bước >= 1.0).
2. greedy_best_first(env, start, goal):
   - Dùng heapq ưu tiên theo h(n) (chỉ nhìn khoảng cách ước lượng tới đích).
   - Trả về SearchResult đầy đủ metrics để so sánh với A* và BFS.
3. a_star(env, start, goal):
   - Dùng heapq ưu tiên theo f(n) = g(n) + h(n) với g(n) tính từ env.step_cost(pos).
   - Đảm bảo path_cost tối ưu bằng UCS nhưng nodes_expanded ít hơn hoặc bằng UCS.
4. Xử lý edge cases (tường/ngoài biên, start == goal, đích không đến được).
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def manhattan_heuristic(a: Position, b: Position) -> float:
    """Khoảng cách Manhattan giữa 2 ô (admissible trên lưới 4 hướng)."""
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))


def greedy_best_first(
    env: ResidentialEnvironment, start: Position, goal: Position
) -> SearchResult:
    """TODO [Thành viên B]: Cài đặt Greedy Best-First Search."""
    raise NotImplementedError("TODO: Implement Greedy Best-First Search")


def a_star(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """TODO [Thành viên B]: Cài đặt A* Search với hàm heuristic admissible."""
    raise NotImplementedError("TODO: Implement A* Search")
