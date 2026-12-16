"""Nhóm 4: Constraint Satisfaction Problems (CSP) - [Thành viên B]."""

from core.environment import ResidentialEnvironment
from core.interfaces import AllocationResult


def allocate_backtracking(env: ResidentialEnvironment) -> AllocationResult:
    """TODO (Ngày 5): Phân công nhiệm vụ cho nhiều robot bằng Backtracking."""
    raise NotImplementedError("TODO: Implement CSP Backtracking")


def allocate_forward_checking(env: ResidentialEnvironment) -> AllocationResult:
    """TODO (Ngày 6): Phân công nhiệm vụ bằng Backtracking + Forward Checking / AC-3."""
    raise NotImplementedError("TODO: Implement CSP Forward Checking / AC-3")


def allocate_min_conflicts(
    env: ResidentialEnvironment, max_steps: int = 1000
) -> AllocationResult:
    """TODO (Ngày 6): Phân công nhiệm vụ bằng Min-Conflicts (tùy chọn mở rộng)."""
    raise NotImplementedError("TODO: Implement CSP Min-Conflicts")
