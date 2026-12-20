"""
Nhóm 4 – CSP: Backtracking + Forward Checking
Người phụ trách: [Thành viên B - Duy]
"""

from core.environment import ResidentialEnvironment
from core.interfaces import AllocationResult


def allocate_forward_checking(env: ResidentialEnvironment) -> AllocationResult:
    """
    TODO [Thành viên B - Duy]: Phân công nhiệm vụ bằng Backtracking + Forward Checking.
    - Sau mỗi bước gán, loại bỏ sớm các robot không còn đủ dung tích/pin khỏi miền của các điểm rác còn lại.
    - So sánh số lần backtracks giảm được so với allocate_backtracking.
    """
    raise NotImplementedError("TODO [B - Duy]: Implement CSP Forward Checking")
