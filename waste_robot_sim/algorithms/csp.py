"""
Nhóm 4: Constraint Satisfaction Problems - CSP (2 thuật toán: Backtracking & Forward Checking)
Phân công:
- [Thành viên A - Tuấn]: allocate_backtracking(env)
- [Thành viên B - Duy]:  allocate_forward_checking(env)
Lịch trình: Ngày 6

Mô hình CSP chung:
- Biến (Variables): danh sách điểm rác chưa thu gom.
- Miền giá trị (Domains): danh sách robot_id có thể nhận.
- Ràng buộc (Constraints): tổng khối lượng rác <= max_capacity và tổng năng lượng ước lượng <= mức pin.
- Trả về AllocationResult(algorithm, feasible, assignments, backtracks, runtime_ms, reason).
"""

from core.environment import ResidentialEnvironment
from core.interfaces import AllocationResult


def allocate_backtracking(env: ResidentialEnvironment) -> AllocationResult:
    """
    TODO [Thành viên A - Tuấn]: Phân công nhiệm vụ cho nhiều robot bằng Backtracking cơ bản.
    - Thử gán từng điểm rác cho từng robot, kiểm tra ràng buộc và đếm số lần quay lui (backtracks).
    """
    raise NotImplementedError("TODO [A - Tuấn]: Implement CSP Backtracking")


def allocate_forward_checking(env: ResidentialEnvironment) -> AllocationResult:
    """
    TODO [Thành viên B - Duy]: Phân công nhiệm vụ bằng Backtracking + Forward Checking.
    - Sau mỗi bước gán, loại bỏ sớm các robot không còn đủ dung tích/pin khỏi miền của các điểm rác còn lại.
    - So sánh số lần backtracks giảm được so với allocate_backtracking.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement CSP Forward Checking")
