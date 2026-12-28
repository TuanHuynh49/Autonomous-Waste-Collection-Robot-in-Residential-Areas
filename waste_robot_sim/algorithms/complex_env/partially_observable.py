"""
Nhóm 5 – Complex Environment: Partially Observable Search
Người phụ trách: [Thành viên B - Duy]

Robot chỉ quan sát được bản đồ trong bán kính cảm biến sensor_radius,
cập nhật dần vào known_grid (-1: chưa biết, 0..4: đã biết) rồi lập lộ trình trên bản đồ nội bộ.
"""

import heapq
from itertools import count
import time
from typing import List

from algorithms.informed.heuristics import manhattan_heuristic
from core.config import (
    CELL_RESTRICTED,
    CELL_WALL,
    DEFAULT_STEP_COST,
    DIRECTIONS_4,
    RESTRICTED_STEP_COST,
)
from core.environment import ResidentialEnvironment
from core.interfaces import Position, SearchResult

UNKNOWN_CELL = -1


def create_unknown_grid(env: ResidentialEnvironment) -> List[List[int]]:
    """Tạo bản đồ nội bộ ban đầu toàn ô chưa quan sát (-1)."""
    return [[UNKNOWN_CELL for _ in range(env.cols)] for _ in range(env.rows)]


def partially_observable_step(
    env: ResidentialEnvironment,
    robot_id: str,
    goal: Position,
    known_grid: List[List[int]],
) -> SearchResult:
    """
    [Thành viên B - Duy] Tìm đường trong môi trường quan sát một phần (Partially Observable).

    - Bước 1 (Quan sát): Cập nhật các ô trong bán kính Manhattan <= robot.sensor_radius
      từ env.grid vào known_grid và ghi nhận vật cản động trong tầm cảm biến.
    - Bước 2 (Lập kế hoạch): Chạy A* trên known_grid (coi ô chưa biết -1 là đi được).
    - Độ phức tạp: Quan sát O(R^2), lập lộ trình O((V + E) log V).
    """
    t0 = time.perf_counter()

    if robot_id not in env.robots:
        raise KeyError(f"Unknown robot_id: {robot_id}")

    robot = env.robots[robot_id]
    start = robot.position
    radius = max(0, robot.sensor_radius)
    rr, rc = start

    # Bước 1: Quan sát các ô trong bán kính cảm biến và cập nhật vào known_grid
    newly_observed = 0
    for r in range(env.rows):
        for c in range(env.cols):
            if abs(r - rr) + abs(c - rc) <= radius:
                if known_grid[r][c] == UNKNOWN_CELL:
                    newly_observed += 1
                known_grid[r][c] = env.grid[r][c]

    observed_cells = sum(1 for row in known_grid for cell in row if cell != UNKNOWN_CELL)
    visible_obstacles = {
        obs.position
        for obs in env.dynamic_obstacles
        if abs(obs.position[0] - rr) + abs(obs.position[1] - rc) <= radius
    }

    def is_passable_known(pos):
        r, c = pos
        if not (0 <= r < env.rows and 0 <= c < env.cols):
            return False
        if known_grid[r][c] == CELL_WALL:
            return False
        if pos in visible_obstacles and pos != start:
            return False
        return True

    def known_step_cost(pos):
        r, c = pos
        if known_grid[r][c] == CELL_RESTRICTED:
            return RESTRICTED_STEP_COST
        return DEFAULT_STEP_COST

    meta = {
        "sensor_radius": radius,
        "newly_observed": newly_observed,
        "observed_cells": observed_cells,
        "visible_obstacles": len(visible_obstacles),
    }

    if not is_passable_known(start) or not is_passable_known(goal):
        return SearchResult(
            algorithm="Partially-Observable",
            found=False,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
            metadata=meta,
        )

    if start == goal:
        return SearchResult(
            algorithm="Partially-Observable",
            found=True,
            path=[start],
            visited_order=[start],
            path_cost=0.0,
            nodes_expanded=1,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
            metadata=meta,
        )

    # Bước 2: Chạy A* trên bản đồ nội bộ known_grid
    frontier = []
    frontier_g = {start: 0.0}
    explored_g = {}
    parent = {start: None}
    visited_order = []
    counter = count()

    start_f = manhattan_heuristic(start, goal) * DEFAULT_STEP_COST
    heapq.heappush(frontier, (start_f, next(counter), start, 0.0))

    while frontier:
        fn, order, node, current_g = heapq.heappop(frontier)
        if frontier_g.get(node) != current_g:
            continue

        del frontier_g[node]
        visited_order.append(node)

        if node == goal:
            path = []
            cur = node
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()

            return SearchResult(
                algorithm="Partially-Observable",
                found=True,
                path=path,
                visited_order=visited_order,
                path_cost=current_g,
                nodes_expanded=len(visited_order),
                runtime_ms=(time.perf_counter() - t0) * 1000.0,
                metadata=meta,
            )

        explored_g[node] = current_g
        r, c = node
        for dr, dc in DIRECTIONS_4:
            child = (r + dr, c + dc)
            if not is_passable_known(child):
                continue

            child_g = current_g + known_step_cost(child)
            child_f = child_g + manhattan_heuristic(child, goal) * DEFAULT_STEP_COST

            if child in explored_g and child_g >= explored_g[child]:
                continue
            if child in frontier_g and child_g >= frontier_g[child]:
                continue

            frontier_g[child] = child_g
            parent[child] = node
            heapq.heappush(frontier, (child_f, next(counter), child, child_g))

    return SearchResult(
        algorithm="Partially-Observable",
        found=False,
        visited_order=visited_order,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
        metadata=meta,
    )
