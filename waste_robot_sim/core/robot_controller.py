"""
Quản lý logic vận hành pin & dung tích rác của Robot
Người phụ trách: [Thành viên A]
Lịch trình: Ngày 5

Nhiệm vụ cần làm trong file này:
1. Kiểm tra dung tích rác của robot:
   - Nếu robot đầy rác (robot.is_full) hoặc không đủ chỗ chứa điểm rác kế tiếp -> điều hướng về điểm tập kết gần nhất (CELL_DUMP) để đổ rác (current_load = 0).
2. Kiểm tra năng lượng pin của robot:
   - Nếu mức pin yếu (robot.is_low_battery) hoặc không đủ pin đi tới mục tiêu + về trạm sạc -> điều hướng về trạm sạc gần nhất (CELL_CHARGE) để sạc đầy.
3. Cập nhật trạng thái sau mỗi bước di chuyển:
   - Trừ pin theo DEFAULT_BATTERY_COST_PER_STEP.
   - Đánh dấu TrashNode.collected = True khi robot tới đúng vị trí rác và cộng vào current_load.
"""
