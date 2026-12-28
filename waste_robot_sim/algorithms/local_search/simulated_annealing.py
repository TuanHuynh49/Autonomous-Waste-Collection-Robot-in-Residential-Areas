"""
Nhóm 3 – Local Search: Simulated Annealing
Người phụ trách: [Thành viên B - Duy]

Tối ưu thứ tự thu gom các điểm rác bằng Simulated Annealing (giảm nhiệt T theo cooling_rate).
"""

import math
import random
import time
from typing import List

from algorithms.local_search.hill_climbing import _route_cost
from core.environment import ResidentialEnvironment
from core.interfaces import OptimizationResult


def _get_random_neighbor(order, rng):
    """Sinh 1 thứ tự lân cận bằng cách hoán đổi (swap) hoặc đảo đoạn (2-opt)."""
    i, j = sorted(rng.sample(range(len(order)), 2))
    neighbor = list(order)
    if rng.random() < 0.5:
        neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
    else:
        neighbor[i : j + 1] = reversed(neighbor[i : j + 1])
    return neighbor


def simulated_annealing(
    env: ResidentialEnvironment,
    robot_id: str,
    trash_ids: List[str],
    T: float = 100.0,
    cooling_rate: float = 0.96,
    min_temperature: float = 0.05,
    seed: int = 42,
) -> OptimizationResult:
    """
    [Thành viên B - Duy] Simulated Annealing tối ưu thứ tự ghé thăm các điểm rác.

    - Nếu neighbor tốt hơn (delta <= 0) -> ACCEPT.
    - Nếu neighbor kém hơn (delta > 0) -> ACCEPT với xác suất exp(-delta / T).
    - Giảm nhiệt dần T = T * cooling_rate cho đến khi T <= min_temperature.
    - Độ phức tạp: Thời gian O(K) bước lặp, Không gian O(n^2) cho cache chi phí đoạn đường.
    """
    t0 = time.perf_counter()

    if robot_id not in env.robots:
        raise KeyError(f"Unknown robot_id: {robot_id}")

    valid_ids = [tid for tid in trash_ids if tid in env.trash_nodes]
    start_pos = env.robots[robot_id].position
    cache = {}

    if len(valid_ids) <= 1:
        total = _route_cost(env, start_pos, valid_ids, cache)
        return OptimizationResult(
            algorithm="Simulated Annealing",
            visit_order=list(valid_ids),
            total_cost=total,
            iterations=0,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )

    rng = random.Random(seed)
    current = list(valid_ids)
    current_cost = _route_cost(env, start_pos, current, cache)

    best_order = list(current)
    best_cost = current_cost
    step = 0

    while T > min_temperature:
        step += 1
        neighbor = _get_random_neighbor(current, rng)
        neighbor_cost = _route_cost(env, start_pos, neighbor, cache)
        delta = neighbor_cost - current_cost

        if delta <= 0:
            accept = True
        elif math.isinf(delta):
            accept = False
        else:
            probability = math.exp(-delta / T)
            accept = rng.random() < probability

        if accept:
            current = neighbor
            current_cost = neighbor_cost
            if current_cost < best_cost:
                best_order = list(current)
                best_cost = current_cost

        T = T * cooling_rate

    return OptimizationResult(
        algorithm="Simulated Annealing",
        visit_order=best_order,
        total_cost=best_cost,
        iterations=step,
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
    )
