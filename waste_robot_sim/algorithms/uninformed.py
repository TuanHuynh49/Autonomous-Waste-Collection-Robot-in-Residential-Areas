"""
Nhóm 1: Uninformed Search (2 thuật toán: BFS & DFS)
Phân công:
- [Thành viên A - Tuấn]: bfs(env, start, goal)
- [Thành viên B - Duy]:  dfs(env, start, goal)
Lịch trình: Ngày 3
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def bfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    TODO [Thành viên A - Tuấn]: Cài đặt Breadth-First Search.
    - Dùng hàng đợi FIFO (collections.deque) và tập visited để tìm đường ít bước nhất.
    - Xử lý edge cases: start/goal là tường hoặc ngoài biên (found=False), start == goal (path=[start], cost=0.0), đích bị chặn.
    - Trả về SearchResult đầy đủ: algorithm="BFS", found, path, visited_order, path_cost, nodes_expanded, runtime_ms.
    """
    raise NotImplementedError("TODO [A - Tuấn]: Implement BFS")


def dfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    TODO [Thành viên B - Duy]: Cài đặt Depth-First Search (dạng lặp dùng stack).
    - Dùng list làm stack (tránh đệ quy gây tràn stack trên bản đồ lớn) + tập visited chống lặp vô hạn.
    - Xử lý đầy đủ edge cases giống BFS.
    - Trả về SearchResult đầy đủ: algorithm="DFS", found, path, visited_order, path_cost, nodes_expanded, runtime_ms.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement DFS")
