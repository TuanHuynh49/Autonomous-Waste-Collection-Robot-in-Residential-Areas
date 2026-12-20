"""
Unit test cho Nhóm 1: Uninformed Search (BFS & DFS)
Phân công:
- [Thành viên A - Tuấn]: viết test cho bfs
- [Thành viên B - Duy]:  viết test cho dfs

Các test case cần viết:
1. [A] test_bfs_shortest_hops: BFS tìm đường ít bước nhất trên map 10x10.
2. [B] test_dfs_valid_no_cycle: DFS tìm đường hợp lệ, không xuyên tường, không lặp vô hạn.
3. [A/B] test_start_equals_goal: Cả BFS và DFS trả về found=True, path=[start], path_cost=0.0.
4. [A/B] test_unreachable_goal: Khi đích bị tường bao kín, cả 2 dừng sạch và trả về found=False.
"""
