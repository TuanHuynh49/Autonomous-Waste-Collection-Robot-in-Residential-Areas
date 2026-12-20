"""
Unit test cho Nhóm 3: Local Search (Hill-Climbing, Simulated Annealing, Local Beam)
Người phụ trách: [Thành viên A]
Lịch trình: Ngày 5

Các test case cần viết trong file này:
1. test_hill_climbing_visits_all_trash: Kết quả visit_order chứa đúng và đủ tất cả trash_ids (không trùng, không thiếu).
2. test_simulated_annealing_improves_or_matches_initial_order: Tổng chi phí sau tối ưu <= thứ tự ban đầu.
3. test_local_beam_search_valid_output: Trả về OptimizationResult đầy đủ total_cost, iterations, runtime_ms.
4. test_empty_or_single_trash_list: Xử lý sạch trường hợp 0 hoặc 1 điểm rác.
"""
