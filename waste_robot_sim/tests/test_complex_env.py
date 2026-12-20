"""
Unit test cho Nhóm 5: Complex Environment Search (Partially Observable & Online Re-planning)
Người phụ trách: [Thành viên A]
Lịch trình: Ngày 7 - Ngày 8

Các test case cần viết trong file này:
1. test_partial_observation_updates_known_map: Robot chỉ phát hiện vật cản trong bán kính sensor_radius.
2. test_online_replan_when_path_blocked: Khi xuất hiện vật cản mới chặn đường cũ, robot lập lại đường vòng thành công.
3. test_dead_end_recovery: Khi gặp ngõ cụt chưa biết trước, robot biết quay đầu tìm hướng khác.
4. test_replan_count_recorded: Kiểm tra metadata ghi nhận đúng số lần phải lập lại lộ trình.
"""
