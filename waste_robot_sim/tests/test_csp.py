"""
Unit test cho Nhóm 4: Constraint Satisfaction Problems (CSP)
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 5 - Ngày 6

Các test case cần viết trong file này:
1. test_backtracking_satisfies_capacity_and_battery: Mọi robot được phân công đều thỏa ràng buộc dung tích rác & mức pin.
2. test_forward_checking_reduces_backtracks: Forward Checking / AC-3 cho kết quả hợp lệ và số backtracks <= Backtracking thường.
3. test_infeasible_assignment: Khi tổng rác vượt khả năng tất cả robot -> trả về feasible=False kèm reason rõ ràng.
4. test_min_conflicts_valid_allocation: Kiểm tra phân công hợp lệ trên bản đồ nhiều điểm rác.
"""
