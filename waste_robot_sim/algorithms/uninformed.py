"""
Nhóm 1: Uninformed Search (BFS, DFS, UCS)
Người phụ trách: [Thành viên A]
Lịch trình: Ngày 3 (Feature 001 - Phase 4)

Nhiệm vụ cần làm trong file này:
1. bfs(env, start, goal):
   - Dùng hàng đợi FIFO (collections.deque) và tập visited để tìm đường ít bước nhất.
   - Không dùng heuristic; trả về SearchResult đầy đủ (path, visited_order, path_cost, nodes_expanded, runtime_ms).
2. dfs(env, start, goal):
   - Dùng stack lặp (list) thay vì đệ quy để tránh tràn stack trên bản đồ lớn.
   - Đánh dấu visited chống lặp vô hạn; trả về SearchResult hợp lệ.
3. ucs(env, start, goal):
   - Dùng priority queue (heapq) ưu tiên theo tổng chi phí g(n) dùng env.step_cost(pos).
   - Tự động tránh khu vực nguy hiểm (chi phí 5.0) nếu có đường vòng an toàn (chi phí 1.0) rẻ hơn.
4. Xử lý edge cases cho cả 3 hàm:
   - start hoặc goal nằm ngoài biên / là tường -> found=False.
   - start == goal -> found=True, path=[start], path_cost=0.0.
   - Đích bị bịt kín không đến được -> thoát sạch, found=False.
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def bfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """TODO [Thành viên A]: Cài đặt Breadth-First Search."""
    raise NotImplementedError("TODO: Implement BFS")


def dfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """TODO [Thành viên A]: Cài đặt Depth-First Search (dạng lặp dùng stack)."""
    raise NotImplementedError("TODO: Implement DFS")


def ucs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """TODO [Thành viên A]: Cài đặt Uniform-Cost Search có trọng số địa hình."""
    raise NotImplementedError("TODO: Implement UCS")
