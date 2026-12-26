"""
Nhóm 4 – Constraint Satisfaction Problems (CSP): Backtracking Search
Người phụ trách: [Thành viên A - Tuấn]

Bám sát mã giả chuẩn trong Russell & Norvig (2020),
Artificial Intelligence: A Modern Approach (4th ed.), Figure 6.5:

    function BACKTRACKING-SEARCH(csp) returns a solution or failure
        return BACKTRACK(csp, {})

    function BACKTRACK(csp, assignment) returns a solution or failure
        if assignment is complete then return assignment
        var <- SELECT-UNASSIGNED-VARIABLE(csp, assignment)
        for each value in ORDER-DOMAIN-VALUES(csp, var, assignment) do
            if value is consistent with assignment then
                add {var = value} to assignment
                result <- BACKTRACK(csp, assignment)
                if result != failure then return result
                remove {var = value} from assignment
        return failure
"""

import time
from typing import Dict, List, Optional

from core.config import DEFAULT_BATTERY_COST_PER_STEP
from core.environment import ResidentialEnvironment
from core.interfaces import AllocationResult, Position


def _manhattan(a: Position, b: Position) -> float:
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))


def _estimate_robot_energy(
    env: ResidentialEnvironment, robot_id: str, assigned_trash_ids: List[str]
) -> float:
    """Ước lượng năng lượng pin cần thiết để robot đi qua các điểm rác được phân công."""
    robot = env.robots[robot_id]
    cur = robot.position
    total_steps = 0.0
    for tid in assigned_trash_ids:
        nxt = env.trash_nodes[tid].position
        total_steps += _manhattan(cur, nxt)
        cur = nxt
    return total_steps * DEFAULT_BATTERY_COST_PER_STEP


def _is_consistent(
    env: ResidentialEnvironment,
    var_trash_id: str,
    robot_id: str,
    assignment: Dict[str, str],
) -> bool:
    """
    Kiểm tra gán {var_trash_id = robot_id} có thỏa mãn mọi ràng buộc CSP hay không:
    1. Ràng buộc dung tích rác: current_load + tổng rác được gán <= max_capacity.
    2. Ràng buộc năng lượng pin: năng lượng ước lượng di chuyển <= battery hiện tại.
    """
    robot = env.robots[robot_id]
    robot_trash = [tid for tid, rid in assignment.items() if rid == robot_id]
    robot_trash.append(var_trash_id)

    # Ràng buộc 1: Dung tích chứa rác
    total_load = robot.current_load + sum(
        env.trash_nodes[tid].amount for tid in robot_trash
    )
    if total_load > robot.max_capacity:
        return False

    # Ràng buộc 2: Mức pin khả dụng
    required_energy = _estimate_robot_energy(env, robot_id, robot_trash)
    if required_energy > robot.battery:
        return False

    return True


def allocate_backtracking(env: ResidentialEnvironment) -> AllocationResult:
    """
    [Thành viên A - Tuấn] CSP Backtracking Search (AIMA 4th Ed., Figure 6.5).

    - Biến (Variables): Danh sách các điểm rác chưa thu gom (uncollected trash_ids).
    - Miền giá trị (Domains): Danh sách các robot_id hiện có trong env.robots.
    - Ràng buộc (Constraints): Dung tích thùng rác (max_capacity) & mức pin (battery).
    - Độ phức tạp: Trường hợp xấu nhất O(d^n) với d = số robot, n = số điểm rác.
    """
    t0 = time.perf_counter()

    variables: List[str] = [
        tid for tid, node in env.trash_nodes.items() if not node.collected
    ]
    domain_robots: List[str] = list(env.robots.keys())

    if not variables:
        return AllocationResult(
            algorithm="CSP-Backtracking",
            feasible=True,
            assignments={rid: [] for rid in domain_robots},
            backtracks=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    if not domain_robots:
        return AllocationResult(
            algorithm="CSP-Backtracking",
            feasible=False,
            assignments={},
            backtracks=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
            reason="No robots available for assignment.",
        )

    backtracks = 0

    def select_unassigned_variable(assignment: Dict[str, str]) -> str:
        for var in variables:
            if var not in assignment:
                return var
        raise RuntimeError("No unassigned variables left.")

    def backtrack(assignment: Dict[str, str]) -> Optional[Dict[str, str]]:
        nonlocal backtracks

        # if assignment is complete then return assignment
        if len(assignment) == len(variables):
            return dict(assignment)

        # var <- SELECT-UNASSIGNED-VARIABLE(csp, assignment)
        var = select_unassigned_variable(assignment)

        # for each value in ORDER-DOMAIN-VALUES(csp, var, assignment) do
        for robot_id in domain_robots:
            # if value is consistent with assignment then
            if _is_consistent(env, var, robot_id, assignment):
                # add {var = value} to assignment
                assignment[var] = robot_id
                result = backtrack(assignment)
                if result is not None:
                    return result
                # remove {var = value} from assignment
                del assignment[var]
                backtracks += 1

        return None

    solution = backtrack({})
    runtime_ms = (time.perf_counter() - t0) * 1000.0

    if solution is None:
        return AllocationResult(
            algorithm="CSP-Backtracking",
            feasible=False,
            assignments={},
            backtracks=backtracks,
            runtime_ms=runtime_ms,
            reason="No feasible assignment satisfies robot capacity and battery constraints.",
        )

    grouped: Dict[str, List[str]] = {rid: [] for rid in domain_robots}
    for tid, rid in solution.items():
        grouped[rid].append(tid)

    return AllocationResult(
        algorithm="CSP-Backtracking",
        feasible=True,
        assignments=grouped,
        backtracks=backtracks,
        runtime_ms=runtime_ms,
    )
