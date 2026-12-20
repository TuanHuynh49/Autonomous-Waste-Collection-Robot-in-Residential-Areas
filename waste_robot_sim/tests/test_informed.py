"""
Unit test cho Nhóm 2: Informed Search (Greedy Best-First & A*)
Phân công:
- [Thành viên A - Tuấn]: test cho greedy_best_first (đã cài đặt)
- [Thành viên B - Duy]:  bổ sung test cho manhattan_heuristic và a_star sau khi cài xong
"""

from pathlib import Path

from algorithms.informed import greedy_best_first, manhattan_heuristic
from algorithms.uninformed import bfs
from core.environment import ResidentialEnvironment

MAPS_DIR = Path(__file__).resolve().parent.parent / "maps"


def _assert_valid_path(env: ResidentialEnvironment, path, start, goal) -> None:
    assert path[0] == start
    assert path[-1] == goal
    for cell in path:
        assert env.is_passable(cell, include_dynamic=False)
    for u, v in zip(path, path[1:]):
        assert abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1


def test_greedy_returns_valid_path_and_fast_on_20x20() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_medium_20x20.json")
    result = greedy_best_first(env, (0, 1), (18, 18))

    assert result.algorithm == "Greedy"
    assert result.found is True
    _assert_valid_path(env, result.path, (0, 1), (18, 18))
    assert result.path_cost == sum(env.step_cost(c) for c in result.path[1:])
    assert result.nodes_expanded == len(result.visited_order)
    assert result.runtime_ms < 100.0


def test_greedy_expands_fewer_nodes_than_bfs_on_open_grid() -> None:
    grid = [[0] * 10 for _ in range(10)]
    env = ResidentialEnvironment(grid=grid, robots=[], trash_nodes=[])

    res_bfs = bfs(env, (0, 0), (9, 9))
    res_greedy = greedy_best_first(env, (0, 0), (9, 9))

    assert res_greedy.found is True
    assert res_greedy.nodes_expanded < res_bfs.nodes_expanded


def test_greedy_start_equals_goal() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    result = greedy_best_first(env, (0, 1), (0, 1))
    assert result.found is True
    assert result.path == [(0, 1)]
    assert result.path_cost == 0.0
    assert result.nodes_expanded == 1


def test_greedy_unreachable_and_invalid_inputs() -> None:
    grid = [
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0],
    ]
    env = ResidentialEnvironment(grid=grid, robots=[], trash_nodes=[])

    res_blocked = greedy_best_first(env, (0, 0), (0, 2))
    assert res_blocked.found is False
    assert res_blocked.path == []

    res_wall = greedy_best_first(env, (0, 0), (0, 1))
    assert res_wall.found is False
    assert res_wall.nodes_expanded == 0


def test_manhattan_heuristic_basic() -> None:
    assert manhattan_heuristic((0, 0), (0, 0)) == 0.0
    assert manhattan_heuristic((1, 2), (4, 6)) == 7.0
