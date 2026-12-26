"""
Unit test cho Nhóm 4: CSP (Backtracking & Forward Checking)
Phân công:
- [Thành viên A - Tuấn]: test cho allocate_backtracking (đã cài đặt)
- [Thành viên B - Duy]:  bổ sung test cho allocate_forward_checking sau khi cài xong
"""

from pathlib import Path

from algorithms.csp import allocate_backtracking
from core.environment import ResidentialEnvironment
from core.models import Robot, TrashNode

MAPS_DIR = Path(__file__).resolve().parent.parent / "maps"


def test_backtracking_satisfies_capacity_and_battery_on_10x10() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    result = allocate_backtracking(env)

    assert result.algorithm == "CSP-Backtracking"
    assert result.feasible is True
    assert result.runtime_ms >= 0.0

    # Tất cả 5 điểm rác đều được phân công đúng 1 lần
    assigned_all = [tid for tids in result.assignments.values() for tid in tids]
    assert sorted(assigned_all) == sorted(env.trash_nodes.keys())

    # Kiểm tra ràng buộc dung tích từng robot
    for rid, tids in result.assignments.items():
        robot = env.robots[rid]
        total_amount = sum(env.trash_nodes[tid].amount for tid in tids)
        assert total_amount <= robot.max_capacity


def test_backtracking_infeasible_when_capacity_exceeded() -> None:
    grid = [[0, 0, 0], [0, 0, 0]]
    robots = [Robot(robot_id="R1", position=(0, 0), max_battery=100.0, max_capacity=3.0)]
    trash = [
        TrashNode(trash_id="T1", position=(0, 1), amount=2.0),
        TrashNode(trash_id="T2", position=(0, 2), amount=2.0),
    ]
    env = ResidentialEnvironment(grid=grid, robots=robots, trash_nodes=trash)

    result = allocate_backtracking(env)
    assert result.feasible is False
    assert result.assignments == {}
    assert result.reason is not None


def test_backtracking_infeasible_when_battery_insufficient() -> None:
    grid = [[0] * 10]
    robots = [Robot(robot_id="R1", position=(0, 0), max_battery=5.0, battery=5.0, max_capacity=10.0)]
    trash = [TrashNode(trash_id="T1", position=(0, 9), amount=1.0)]
    env = ResidentialEnvironment(grid=grid, robots=robots, trash_nodes=trash)

    result = allocate_backtracking(env)
    assert result.feasible is False
    assert result.assignments == {}


def test_backtracking_no_uncollected_trash() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    for t in env.trash_nodes.values():
        t.collected = True

    result = allocate_backtracking(env)
    assert result.feasible is True
    assert all(len(tids) == 0 for tids in result.assignments.values())
