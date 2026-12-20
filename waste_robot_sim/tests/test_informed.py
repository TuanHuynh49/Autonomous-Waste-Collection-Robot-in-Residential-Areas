"""
Unit test cho Nhóm 2: Informed Search (Greedy Best-First, A*)
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 3 (Feature 001 - Phase 5)

Các test case cần viết trong file này:
1. test_manhattan_heuristic_admissible: Kiểm tra h(a, b) >= 0 và không vượt quá chi phí thực tế.
2. test_a_star_matches_ucs_optimal_cost: Trên map 10x10 và 20x20, a_star.path_cost == ucs.path_cost.
3. test_a_star_expands_fewer_or_equal_nodes_than_ucs: Kiểm chứng hiệu quả cắt giảm số node mở rộng của A*.
4. test_greedy_returns_valid_path: Greedy Best-First trả về đường đi hợp lệ không xuyên tường.
5. test_performance_under_100ms_on_20x20: Thời gian chạy của A* và Greedy trên map 20x20 < 100 ms.
6. test_edge_cases: start == goal và đích không đến được (found=False) cho cả Greedy và A*.
"""
