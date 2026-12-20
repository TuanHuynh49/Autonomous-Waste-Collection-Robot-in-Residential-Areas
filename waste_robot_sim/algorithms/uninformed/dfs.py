"""
Nhóm 1 – Uninformed Search: Depth-First Search (DFS)
Người phụ trách: [Thành viên B - Duy]
"""

from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult


def dfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult:
    """
    TODO [Thành viên B - Duy]: Cài đặt Depth-First Search (dạng lặp dùng stack).
    - Dùng list làm stack (tránh đệ quy gây tràn stack trên bản đồ lớn) + tập visited chống lặp vô hạn.
    - Xử lý edge cases: start/goal là tường hoặc ngoài biên (found=False), start == goal, đích bị chặn.
    - Trả về SearchResult đầy đủ: algorithm="DFS", found, path, visited_order, path_cost, nodes_expanded, runtime_ms.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement DFS")
