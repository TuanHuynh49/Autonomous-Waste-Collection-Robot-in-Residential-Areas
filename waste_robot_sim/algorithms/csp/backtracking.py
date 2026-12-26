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

from core.config import DEFAULT_BATTERY_COST_PER_STEP
from core.environment import ResidentialEnvironment
from core.interfaces import AllocationResult


def _manhattan(a, b):
    """Tính khoảng cách Manhattan giữa 2 ô."""
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))


def _is_consistent(env, trash_id, robot_id, assignment):
    """
    Kiểm tra khi gán thêm điểm rác trash_id cho robot_id có vi phạm ràng buộc nào không:
    1. Ràng buộc dung tích rác: tổng rác của robot <= max_capacity.
    2. Ràng buộc năng lượng pin: tổng năng lượng ước lượng <= battery hiện tại.
    """
    robot = env.robots[robot_id]

    # Lấy danh sách các điểm rác đã gán cho robot_id + điểm rác mới
    robot_trash = []
    for tid, rid in assignment.items():
        if rid == robot_id:
            robot_trash.append(tid)
    robot_trash.append(trash_id)

    # Kiểm tra ràng buộc 1: Dung tích thùng rác
    total_load = robot.current_load
    for tid in robot_trash:
        total_load += env.trash_nodes[tid].amount
    if total_load > robot.max_capacity:
        return False

    # Kiểm tra ràng buộc 2: Năng lượng pin ước lượng
    cur_pos = robot.position
    total_steps = 0.0
    for tid in robot_trash:
        nxt_pos = env.trash_nodes[tid].position
        total_steps += _manhattan(cur_pos, nxt_pos)
        cur_pos = nxt_pos

    required_energy = total_steps * DEFAULT_BATTERY_COST_PER_STEP
    if required_energy > robot.battery:
        return False

    return True


def _backtrack(env, variables, domain_robots, assignment, stats):
    """Hàm đệ quy BACKTRACK(csp, assignment) đúng theo Figure 6.5 (AIMA 2020)."""
    # if assignment is complete then return assignment
    if len(assignment) == len(variables):
        return dict(assignment)

    # var <- SELECT-UNASSIGNED-VARIABLE(csp, assignment)
    var = None
    for tid in variables:
        if tid not in assignment:
            var = tid
            break

    # for each value in ORDER-DOMAIN-VALUES(csp, var, assignment) do
    for robot_id in domain_robots:
        if _is_consistent(env, var, robot_id, assignment):
            # add {var = value} to assignment
            assignment[var] = robot_id

            result = _backtrack(env, variables, domain_robots, assignment, stats)
            if result is not None:
                return result

            # remove {var = value} from assignment (quay lui)
            del assignment[var]
            stats["backtracks"] += 1

    return None


def allocate_backtracking(env: ResidentialEnvironment) -> AllocationResult:
    """
    [Thành viên A - Tuấn] CSP Backtracking Search (AIMA 4th Ed., Figure 6.5).

    - Biến (Variables): Các điểm rác chưa thu gom.
    - Miền giá trị (Domains): Danh sách các robot_id.
    - Ràng buộc (Constraints): Dung tích thùng rác & mức pin.
    - Độ phức tạp: Trường hợp xấu nhất O(d^n) với d = số robot, n = số điểm rác.
    """
    t0 = time.perf_counter()

    # Tập biến: chỉ lấy các điểm rác chưa thu gom
    variables = []
    for tid, node in env.trash_nodes.items():
        if not node.collected:
            variables.append(tid)

    domain_robots = list(env.robots.keys())

    if len(variables) == 0:
        empty_assignments = {}
        for rid in domain_robots:
            empty_assignments[rid] = []
        return AllocationResult(
            algorithm="CSP-Backtracking",
            feasible=True,
            assignments=empty_assignments,
            backtracks=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    if len(domain_robots) == 0:
        return AllocationResult(
            algorithm="CSP-Backtracking",
            feasible=False,
            assignments={},
            backtracks=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
            reason="No robots available for assignment.",
        )

    stats = {"backtracks": 0}
    solution = _backtrack(env, variables, domain_robots, {}, stats)
    runtime_ms = (time.perf_counter() - t0) * 1000.0

    if solution is None:
        return AllocationResult(
            algorithm="CSP-Backtracking",
            feasible=False,
            assignments={},
            backtracks=stats["backtracks"],
            runtime_ms=runtime_ms,
            reason="No feasible assignment satisfies robot capacity and battery constraints.",
        )

    # Gom kết quả theo dạng robot_id -> [danh sách trash_id]
    grouped = {}
    for rid in domain_robots:
        grouped[rid] = []
    for tid, rid in solution.items():
        grouped[rid].append(tid)

    return AllocationResult(
        algorithm="CSP-Backtracking",
        feasible=True,
        assignments=grouped,
        backtracks=stats["backtracks"],
        runtime_ms=runtime_ms,
    )
