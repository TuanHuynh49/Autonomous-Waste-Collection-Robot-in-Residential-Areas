"""
Unit test cho Nhóm 4: CSP (Backtracking & Forward Checking)
Phân công:
- [Thành viên A - Tuấn]: test cho allocate_backtracking (đã cài đặt)
- [Thành viên B - Duy]:  bổ sung test cho allocate_forward_checking sau khi cài xong
"""

from pathlib import Path

from algorithms.csp import allocate_backtracking, allocate_forward_checking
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


# === [Thành viên B - Duy] Unit tests cho Forward Checking ===


def test_forward_checking_satisfies_constraints_on_10x10_and_20x20() -> None:
    for map_name in ("map_small_10x10.json", "map_medium_20x20.json"):
        env = ResidentialEnvironment.from_json(MAPS_DIR / map_name)
        result = allocate_forward_checking(env)

        assert result.algorithm == "CSP-ForwardChecking"
        assert result.feasible is True
        assert result.runtime_ms >= 0.0

        assigned_all = [tid for tids in result.assignments.values() for tid in tids]
        assert sorted(assigned_all) == sorted(env.trash_nodes.keys())

        for rid, tids in result.assignments.items():
            robot = env.robots[rid]
            total_amount = sum(env.trash_nodes[tid].amount for tid in tids)
            assert total_amount <= robot.max_capacity


def test_forward_checking_reduces_backtracks_compared_to_backtracking() -> None:
    # Kịch bản nhiều điểm rác nhỏ đặt trước và 1 điểm rác nặng (amount=5) đặt cuối:
    # Backtracking thường thử nhét hết rác nhỏ vào R1 trước rồi mới phát hiện T5 không vừa,
    # phải quay lui nhiều lần; Forward Checking + MRV phát hiện và cắt tỉa sớm hơn hẳn.
    grid = [[0] * 6 for _ in range(2)]
    robots = [
        Robot(robot_id="R1", position=(0, 0), max_battery=100.0, max_capacity=5.0),
        Robot(robot_id="R2", position=(1, 0), max_battery=100.0, max_capacity=4.0),
    ]
    trash = [
        TrashNode(trash_id="T1", position=(0, 1), amount=1.0),
        TrashNode(trash_id="T2", position=(0, 2), amount=1.0),
        TrashNode(trash_id="T3", position=(0, 3), amount=1.0),
        TrashNode(trash_id="T4", position=(0, 4), amount=1.0),
        TrashNode(trash_id="T5", position=(0, 5), amount=5.0),  # Chỉ R1 mới chứa được T5
    ]
    env = ResidentialEnvironment(grid=grid, robots=robots, trash_nodes=trash)

    res_bt = allocate_backtracking(env)
    res_fc = allocate_forward_checking(env)

    assert res_bt.feasible is True
    assert res_fc.feasible is True
    assert res_fc.backtracks < res_bt.backtracks


def test_forward_checking_infeasible_cases() -> None:
    grid = [[0, 0, 0], [0, 0, 0]]
    robots = [Robot(robot_id="R1", position=(0, 0), max_battery=100.0, max_capacity=3.0)]
    trash = [
        TrashNode(trash_id="T1", position=(0, 1), amount=2.0),
        TrashNode(trash_id="T2", position=(0, 2), amount=2.0),
    ]
    env = ResidentialEnvironment(grid=grid, robots=robots, trash_nodes=trash)

    result = allocate_forward_checking(env)
    assert result.feasible is False
    assert result.assignments == {}
    assert result.reason is not None
