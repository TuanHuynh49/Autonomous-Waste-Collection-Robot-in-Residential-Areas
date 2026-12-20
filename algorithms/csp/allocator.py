"""
Nhóm 4: Constraint Satisfaction Problems (CSP)
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 5 - Ngày 6

Nhiệm vụ cần làm trong file này:
1. Mô hình hóa CSP phân công điểm rác cho nhiều robot:
   - Biến (Variables): danh sách các điểm rác chưa thu gom.
   - Miền giá trị (Domains): danh sách robot_id có thể đảm nhận.
   - Ràng buộc (Constraints):
     + Tổng khối lượng rác giao cho mỗi robot <= max_capacity (hoặc tính cả lượt về đổ rác).
     + Tổng năng lượng ước lượng <= mức pin khả dụng.
     + Phạm vi hoạt động và giới hạn thời gian thực hiện.
2. allocate_backtracking(env):
   - Quay lui cơ bản, đếm số lần backtrack và trả về AllocationResult.
3. allocate_forward_checking(env):
   - Kết hợp Forward Checking / Arc Consistency (AC-3) và heuristic chọn biến (MRV)
     để cắt tỉa miền giá trị sớm, so sánh số lần backtrack với Backtracking thường.
4. allocate_min_conflicts(env, max_steps=1000):
   - Cài đặt Min-Conflicts (tùy chọn mở rộng cho bài toán nhiều điểm rác).
"""

from core.environment import ResidentialEnvironment
from core.interfaces import AllocationResult


def allocate_backtracking(env: ResidentialEnvironment) -> AllocationResult:
    """TODO [Thành viên B]: Phân công nhiệm vụ cho nhiều robot bằng Backtracking."""
    raise NotImplementedError("TODO: Implement CSP Backtracking")


def allocate_forward_checking(env: ResidentialEnvironment) -> AllocationResult:
    """TODO [Thành viên B]: Phân công nhiệm vụ bằng Backtracking + Forward Checking / AC-3."""
    raise NotImplementedError("TODO: Implement CSP Forward Checking / AC-3")


def allocate_min_conflicts(
    env: ResidentialEnvironment, max_steps: int = 1000
) -> AllocationResult:
    """TODO [Thành viên B]: Phân công nhiệm vụ bằng Min-Conflicts."""
    raise NotImplementedError("TODO: Implement CSP Min-Conflicts")
