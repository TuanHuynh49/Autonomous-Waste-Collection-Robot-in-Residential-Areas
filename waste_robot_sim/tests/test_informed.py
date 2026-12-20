"""
Unit test cho Nhóm 2: Informed Search (Greedy Best-First & A*)
Phân công:
- [Thành viên A - Tuấn]: viết test cho greedy_best_first
- [Thành viên B - Duy]:  viết test cho manhattan_heuristic và a_star

Các test case cần viết:
1. [B] test_manhattan_heuristic_admissible: h(a, b) >= 0 và không vượt quá chi phí thực tế.
2. [B] test_a_star_avoids_restricted_zone: A* tránh khu nguy hiểm (cost=5) khi có đường vòng rẻ hơn.
3. [B] test_a_star_expands_fewer_nodes_than_bfs: A* mở rộng ít node hơn BFS trên map 10x10 / 20x20.
4. [A] test_greedy_returns_valid_path: Greedy Best-First trả về đường hợp lệ và chạy < 100 ms trên map 20x20.
5. [A/B] test_edge_cases: start == goal và đích không đến được (found=False) cho cả Greedy và A*.
"""
