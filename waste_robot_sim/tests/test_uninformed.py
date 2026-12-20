"""
Unit test cho Nhóm 1: Uninformed Search (BFS, DFS, UCS)
Người phụ trách: [Thành viên A]
Lịch trình: Ngày 3 (Feature 001 - Phase 4)

Các test case cần viết trong file này:
1. test_bfs_shortest_hops: BFS tìm được đường hợp lệ có số bước ngắn nhất trên map 10x10.
2. test_dfs_valid_no_cycle: DFS tìm được đường hợp lệ không xuyên tường và không bị lặp vô hạn.
3. test_ucs_avoids_restricted_zone: UCS chọn đường vòng an toàn có tổng chi phí thấp hơn đường đi qua khu nguy hiểm (cost=5).
4. test_start_equals_goal: Cả 3 thuật toán trả về found=True, path=[start], path_cost=0.0.
5. test_unreachable_goal: Khi đích bị tường bao kín, cả 3 thuật toán dừng sạch và trả về found=False.
6. test_out_of_bounds_or_wall_input: Start/goal là tường hoặc ngoài biên -> found=False.
"""
