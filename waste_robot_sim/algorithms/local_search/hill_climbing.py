"""
Nhóm 3 – Local Search: Steepest-Ascent Hill-Climbing
Người phụ trách: [Thành viên A - Tuấn]

Bám sát mã giả chuẩn trong Russell & Norvig (2020),
Artificial Intelligence: A Modern Approach (4th ed.), Figure 4.2:

    function HILL-CLIMBING(problem) returns a state that is a local maximum
        current <- problem.INITIAL
        while true do
            neighbor <- a highest-valued successor state of current
            if VALUE(neighbor) <= VALUE(current) then return current
            current <- neighbor
"""

import time
from typing import Dict, List, Tuple

from algorithms.informed.a_star import a_star
from algorithms.uninformed.bfs import bfs
from core.environment import ResidentialEnvironment
from core.interfaces import OptimizationResult, Position


def _segment_cost(
    env: ResidentialEnvironment,
    a: Position,
    b: Position,
    cache: Dict[Tuple[Position, Position], float],
) -> float:
    """Tính chi phí di chuyển thực tế giữa 2 ô (ưu tiên A*, fallback sang BFS nếu A* chưa cài)."""
    key = (a, b)
    if key in cache:
        return cache[key]

    try:
        res = a_star(env, a, b)
    except NotImplementedError:
        res = bfs(env, a, b)

    cost = res.path_cost if res.found else float("inf")
    cache[key] = cost
    return cost


def _route_cost(
    env: ResidentialEnvironment,
    start_pos: Position,
    order: List[str],
    cache: Dict[Tuple[Position, Position], float],
) -> float:
    """Tính tổng chi phí lộ trình bắt đầu từ vị trí robot đi qua lần lượt các trash_id trong order."""
    if not order:
        return 0.0
    total = 0.0
    cur = start_pos
    for tid in order:
        nxt = env.trash_nodes[tid].position
        seg = _segment_cost(env, cur, nxt, cache)
        if seg == float("inf"):
            return float("inf")
        total += seg
        cur = nxt
    return total


def _generate_successors(state: List[str]) -> List[List[str]]:
    """Sinh tất cả trạng thái lân cận bằng phép hoán đổi cặp (swap) 2 vị trí bất kỳ."""
    successors: List[List[str]] = []
    n = len(state)
    for i in range(n):
        for j in range(i + 1, n):
            nxt = list(state)
            nxt[i], nxt[j] = nxt[j], nxt[i]
            successors.append(nxt)
    return successors


def hill_climbing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """
    [Thành viên A - Tuấn] Steepest-Ascent Hill-Climbing (AIMA 4th Ed., Figure 4.2).

    - Trạng thái (state): Hoán vị danh sách trash_ids biểu diễn thứ tự thu gom rác.
    - Hàm giá trị VALUE(state) = -total_route_cost(state) (tối đa hóa VALUE <=> tối thiểu hóa chi phí).
    - Phép sinh lân cận: Hoán đổi cặp (pairwise swap), mỗi vòng chọn lân cận có VALUE cao nhất.
    - Điều kiện dừng: VALUE(neighbor) <= VALUE(current) (đạt cực trị địa phương).
    - Độ phức tạp mỗi bước lặp: O(n^2) lân cận với n = len(trash_ids) (chi phí đoạn đường được cache).
    """
    t0 = time.perf_counter()

    if robot_id not in env.robots:
        raise KeyError(f"Unknown robot_id: {robot_id}")

    valid_ids = [tid for tid in trash_ids if tid in env.trash_nodes]
    start_pos = env.robots[robot_id].position
    cost_cache: Dict[Tuple[Position, Position], float] = {}

    if len(valid_ids) <= 1:
        total = _route_cost(env, start_pos, valid_ids, cost_cache)
        return OptimizationResult(
            algorithm="Hill-Climbing",
            visit_order=list(valid_ids),
            total_cost=total,
            iterations=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    # current <- problem.INITIAL
    current = list(valid_ids)
    current_cost = _route_cost(env, start_pos, current, cost_cache)
    current_value = -current_cost
    iterations = 0

    # while true do
    while True:
        iterations += 1
        successors = _generate_successors(current)

        # neighbor <- a highest-valued successor state of current
        best_neighbor = current
        best_cost = current_cost
        best_value = current_value

        for candidate in successors:
            cand_cost = _route_cost(env, start_pos, candidate, cost_cache)
            cand_value = -cand_cost
            if cand_value > best_value:
                best_neighbor = candidate
                best_cost = cand_cost
                best_value = cand_value

        # if VALUE(neighbor) <= VALUE(current) then return current
        if best_value <= current_value:
            return OptimizationResult(
                algorithm="Hill-Climbing",
                visit_order=current,
                total_cost=current_cost,
                iterations=iterations,
                runtime_ms=(time.perf_counter() - t0) * 1000.0,
            )

        # current <- neighbor
        current = best_neighbor
        current_cost = best_cost
        current_value = best_value
