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
from typing import List

from algorithms.informed.a_star import a_star
from algorithms.uninformed.bfs import bfs
from core.environment import ResidentialEnvironment
from core.interfaces import OptimizationResult


def _segment_cost(env, a, b, cache):
    """Tính chi phí di chuyển giữa 2 ô (ưu tiên A*, nếu A* chưa cài thì dùng BFS) và lưu vào cache."""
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


def _route_cost(env, start_pos, order, cache):
    """Tính tổng chi phí khi robot đi từ start_pos qua lần lượt các điểm rác trong order."""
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


def _generate_neighbors(state):
    """Sinh tất cả thứ tự lân cận bằng cách hoán đổi (swap) từng cặp vị trí."""
    neighbors = []
    n = len(state)
    for i in range(n):
        for j in range(i + 1, n):
            nxt = list(state)
            nxt[i], nxt[j] = nxt[j], nxt[i]
            neighbors.append(nxt)
    return neighbors


def hill_climbing(
    env: ResidentialEnvironment, robot_id: str, trash_ids: List[str]
) -> OptimizationResult:
    """
    [Thành viên A - Tuấn] Steepest-Ascent Hill-Climbing (AIMA 4th Ed., Figure 4.2).

    - Trạng thái (state): Thứ tự danh sách trash_ids.
    - Hàm mục tiêu VALUE(state) = -route_cost(state) (tối đa hóa VALUE <=> giảm tổng chi phí).
    - Dừng khi không còn lân cận nào tốt hơn (đạt cực trị địa phương).
    - Độ phức tạp mỗi vòng lặp: O(n^2) với n = len(trash_ids).
    """
    t0 = time.perf_counter()

    if robot_id not in env.robots:
        raise KeyError(f"Unknown robot_id: {robot_id}")

    # Lọc các trash_id hợp lệ có trên bản đồ
    valid_ids = []
    for tid in trash_ids:
        if tid in env.trash_nodes:
            valid_ids.append(tid)

    start_pos = env.robots[robot_id].position
    cache = {}

    # Nếu có 0 hoặc 1 điểm rác thì không cần đổi thứ tự
    if len(valid_ids) <= 1:
        total = _route_cost(env, start_pos, valid_ids, cache)
        return OptimizationResult(
            algorithm="Hill-Climbing",
            visit_order=list(valid_ids),
            total_cost=total,
            iterations=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    # current <- problem.INITIAL
    current = list(valid_ids)
    current_cost = _route_cost(env, start_pos, current, cache)
    current_value = -current_cost
    iterations = 0

    while True:
        iterations += 1
        best_neighbor = current
        best_cost = current_cost
        best_value = current_value

        # Tìm lân cận có VALUE cao nhất (tức tổng chi phí nhỏ nhất)
        for candidate in _generate_neighbors(current):
            cand_cost = _route_cost(env, start_pos, candidate, cache)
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
