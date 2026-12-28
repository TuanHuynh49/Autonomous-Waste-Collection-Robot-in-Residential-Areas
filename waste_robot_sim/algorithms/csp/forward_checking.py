"""
Nhóm 4 – Constraint Satisfaction Problems (CSP): Backtracking + Inference (Forward Checking)
Người phụ trách: [Thành viên B - Duy]

Cài đặt Backtracking kết hợp hàm inference (Forward Checking) cắt tỉa miền giá trị sớm.
"""

import time

from algorithms.csp.backtracking import _is_consistent
from core.environment import ResidentialEnvironment
from core.interfaces import AllocationResult


def _select_unassigned_variable(variables, A, current_domains):
    """Chọn điểm rác chưa gán có ít robot phù hợp nhất (MRV)."""
    best_var = None
    best_len = float("inf")
    for var in variables:
        if var not in A:
            d_len = len(current_domains[var])
            if d_len < best_len:
                best_len = d_len
                best_var = var
    return best_var


def allocate_forward_checking(env: ResidentialEnvironment) -> AllocationResult:
    """
    [Thành viên B - Duy] CSP Backtracking + Inference (Forward Checking).

    - Biến (variables): các điểm rác chưa thu gom.
    - Miền (domains): danh sách robot_id còn đủ dung tích rác và pin.
    - Hàm inference: sau khi gán A[var] = value, loại bỏ các robot không còn hợp lệ
      khỏi miền của mọi biến chưa gán; nếu có miền rỗng -> trả về None (quay lui ngay).
    - Độ phức tạp: Xấu nhất O(d^n), thực tế giảm mạnh số lần backtracks so với Backtracking thường.
    """
    t0 = time.perf_counter()

    variables = [tid for tid, node in env.trash_nodes.items() if not node.collected]
    robot_ids = list(env.robots.keys())

    if len(variables) == 0:
        return AllocationResult(
            algorithm="CSP-ForwardChecking",
            feasible=True,
            assignments={rid: [] for rid in robot_ids},
            backtracks=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    if len(robot_ids) == 0:
        return AllocationResult(
            algorithm="CSP-ForwardChecking",
            feasible=False,
            assignments={},
            backtracks=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
            reason="No robots available for assignment.",
        )

    # Khởi tạo miền giá trị ban đầu cho từng điểm rác
    domains = {}
    for var in variables:
        domains[var] = [rid for rid in robot_ids if _is_consistent(env, var, rid, {})]
        if len(domains[var]) == 0:
            return AllocationResult(
                algorithm="CSP-ForwardChecking",
                feasible=False,
                assignments={},
                backtracks=0,
                runtime_ms=(time.perf_counter() - t0) * 1000.0,
                reason=f"Trash '{var}' exceeds capacity or battery of all robots.",
            )

    backtracks = 0

    def inference(A, current_domains):
        """Forward Checking: lọc miền các biến chưa gán; trả về None nếu có miền rỗng."""
        new_domains = {}
        for other in variables:
            if other in A:
                continue
            valid = [
                rid for rid in current_domains[other] if _is_consistent(env, other, rid, A)
            ]
            if len(valid) == 0:
                return None
            new_domains[other] = valid
        return new_domains

    def _backtrack(A, current_domains):
        nonlocal backtracks
        if len(A) == len(variables):
            return dict(A)

        var = _select_unassigned_variable(variables, A, current_domains)

        for value in current_domains[var]:
            if _is_consistent(env, var, value, A):
                A[var] = value
                new_domains = inference(A, current_domains)

                if new_domains is not None:
                    result = _backtrack(A, new_domains)
                    if result is not None:
                        return result

                # Quay lui (BACKTRACK - REMOVE)
                del A[var]
                backtracks += 1

        return None

    solution = _backtrack({}, domains)
    runtime_ms = (time.perf_counter() - t0) * 1000.0

    if solution is None:
        return AllocationResult(
            algorithm="CSP-ForwardChecking",
            feasible=False,
            assignments={},
            backtracks=backtracks,
            runtime_ms=runtime_ms,
            reason="No feasible assignment satisfies robot capacity and battery constraints.",
        )

    grouped = {rid: [] for rid in robot_ids}
    for tid, rid in solution.items():
        grouped[rid].append(tid)

    return AllocationResult(
        algorithm="CSP-ForwardChecking",
        feasible=True,
        assignments=grouped,
        backtracks=backtracks,
        runtime_ms=runtime_ms,
    )
