"""
Unit test cho Nhóm 5: Complex Environment (Online Re-planning & Partially Observable)
Phân công:
- [Thành viên A - Tuấn]: viết test cho online_replan_step
- [Thành viên B - Duy]:  viết test cho partially_observable_step

Các test case cần viết:
1. [A] test_online_replan_when_path_blocked: Khi vật cản mới chặn đường cũ, lập lại đường vòng thành công.
2. [A] test_replan_count_recorded: metadata ghi nhận đúng số lần lập lại lộ trình.
3. [B] test_partial_observation_updates_known_map: Robot chỉ cập nhật các ô trong bán kính sensor_radius.
4. [B] test_dead_end_recovery: Khi phát hiện ngõ cụt mới trên known_grid, robot tự đổi hướng.
"""
