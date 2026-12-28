"""
Unit test cho Nhóm 1: Uninformed Search (BFS & DFS)
Phân công:
- [Thành viên A - Tuấn]: test cho bfs (đã cài đặt)
- [Thành viên B - Duy]:  bổ sung test cho dfs sau khi cài xong
"""

from pathlib import Path

from algorithms.uninformed import bfs, dfs
from core.environment import ResidentialEnvironment

MAPS_DIR = Path(__file__).resolve().parent.parent / "maps"


def _assert_valid_path(env: ResidentialEnvironment, path, start, goal) -> None:
    assert path[0] == start
    assert path[-1] == goal
    for cell in path:
        assert env.is_passable(cell, include_dynamic=False)
    for u, v in zip(path, path[1:]):
        assert abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1


def test_bfs_shortest_hops_on_open_grid() -> None:
    grid = [
        [0, 0, 0, 0],
        [0, 1, 1, 0],
        [0, 0, 0, 0],
    ]
    env = ResidentialEnvironment(grid=grid, robots=[], trash_nodes=[])
    result = bfs(env, (0, 0), (2, 3))

    assert result.algorithm == "BFS"
    assert result.found is True
    _assert_valid_path(env, result.path, (0, 0), (2, 3))
    # Đường ngắn nhất theo số bước từ (0, 0) -> (2, 3) là 5 bước (6 ô)
    assert len(result.path) - 1 == 5
    assert result.path_cost == 5.0
    assert result.nodes_expanded == len(result.visited_order)
    assert result.runtime_ms >= 0.0


def test_bfs_on_map_10x10_and_20x20() -> None:
    env10 = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    res10 = bfs(env10, (0, 1), (8, 8))
    assert res10.found is True
    _assert_valid_path(env10, res10.path, (0, 1), (8, 8))

    env20 = ResidentialEnvironment.from_json(MAPS_DIR / "map_medium_20x20.json")
    res20 = bfs(env20, (0, 1), (18, 18))
    assert res20.found is True
    _assert_valid_path(env20, res20.path, (0, 1), (18, 18))
    assert res20.runtime_ms < 100.0


def test_bfs_start_equals_goal() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    result = bfs(env, (0, 1), (0, 1))
    assert result.found is True
    assert result.path == [(0, 1)]
    assert result.visited_order == [(0, 1)]
    assert result.path_cost == 0.0
    assert result.nodes_expanded == 1


def test_bfs_unreachable_goal() -> None:
    grid = [
        [0, 0, 1, 0],
        [0, 0, 1, 0],
        [1, 1, 1, 0],
    ]
    env = ResidentialEnvironment(grid=grid, robots=[], trash_nodes=[])
    result = bfs(env, (0, 0), (0, 3))
    assert result.found is False
    assert result.path == []
    assert result.path_cost == 0.0
    assert result.nodes_expanded == 4


def test_bfs_out_of_bounds_or_wall() -> None:
    grid = [[0, 1], [0, 0]]
    env = ResidentialEnvironment(grid=grid, robots=[], trash_nodes=[])

    res_wall = bfs(env, (0, 0), (0, 1))
    assert res_wall.found is False
    assert res_wall.nodes_expanded == 0

    res_oob = bfs(env, (-1, 0), (1, 1))
    assert res_oob.found is False
    assert res_oob.nodes_expanded == 0


# === [Thành viên B - Duy] Unit tests cho DFS ===


def test_dfs_returns_valid_cycle_free_path_on_maps() -> None:
    env10 = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    res10 = dfs(env10, (0, 1), (8, 8))
    assert res10.algorithm == "DFS"
    assert res10.found is True
    _assert_valid_path(env10, res10.path, (0, 1), (8, 8))
    assert len(res10.path) == len(set(res10.path))  # Không đi lặp ô
    assert res10.path_cost == sum(env10.step_cost(c) for c in res10.path[1:])
    assert res10.nodes_expanded == len(res10.visited_order)
    assert res10.runtime_ms >= 0.0

    env20 = ResidentialEnvironment.from_json(MAPS_DIR / "map_medium_20x20.json")
    res20 = dfs(env20, (0, 1), (18, 18))
    assert res20.found is True
    _assert_valid_path(env20, res20.path, (0, 1), (18, 18))
    assert res20.runtime_ms < 100.0


def test_dfs_start_equals_goal() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    result = dfs(env, (0, 1), (0, 1))
    assert result.algorithm == "DFS"
    assert result.found is True
    assert result.path == [(0, 1)]
    assert result.visited_order == [(0, 1)]
    assert result.path_cost == 0.0
    assert result.nodes_expanded == 1


def test_dfs_unreachable_and_invalid_inputs() -> None:
    grid = [
        [0, 0, 1, 0],
        [0, 0, 1, 0],
        [1, 1, 1, 0],
    ]
    env = ResidentialEnvironment(grid=grid, robots=[], trash_nodes=[])

    res_blocked = dfs(env, (0, 0), (0, 3))
    assert res_blocked.found is False
    assert res_blocked.path == []
    assert res_blocked.path_cost == 0.0
    assert res_blocked.nodes_expanded == 4

    res_wall = dfs(env, (0, 0), (0, 2))
    assert res_wall.found is False
    assert res_wall.nodes_expanded == 0

    res_oob = dfs(env, (-1, 0), (0, 0))
    assert res_oob.found is False
    assert res_oob.nodes_expanded == 0
