"""Unit test cho core/robot_controller.py và core/dynamic_sim.py - [Thành viên A - Tuấn]."""

import random

from core.config import CELL_CHARGE, CELL_DUMP, CELL_EMPTY, CELL_WALL
from core.dynamic_sim import (
    block_cell_temporarily,
    step_dynamic_obstacles,
    unblock_cell,
)
from core.environment import ResidentialEnvironment
from core.models import DynamicObstacle, Robot, TrashNode
from core.robot_controller import nearest_station, needs_charge, needs_dump, step_robot


def test_robot_collect_dump_and_charge_lifecycle() -> None:
    # Hàng đơn giản: [robot(0,0), trash(0,1), dump(0,2), charge(0,3)]
    grid = [[CELL_EMPTY, CELL_EMPTY, CELL_DUMP, CELL_CHARGE]]
    robot = Robot(robot_id="R1", position=(0, 0), max_battery=10.0, battery=10.0, max_capacity=2.0)
    trash = [TrashNode(trash_id="T1", position=(0, 1), amount=2.0)]
    env = ResidentialEnvironment(grid=grid, robots=[robot], trash_nodes=trash)

    # Bước 1: sang (0, 1) -> thu gom T1, đầy thùng rác
    ev1 = step_robot(env, "R1", (0, 1))
    assert ev1["moved"] is True
    assert ev1["collected_trash_id"] == "T1"
    assert robot.current_load == 2.0
    assert needs_dump(robot) is True
    assert robot.battery == 9.0

    # Bước 2: sang (0, 2) -> điểm tập kết, tự đổ rác
    ev2 = step_robot(env, "R1", (0, 2))
    assert ev2["dumped"] is True
    assert robot.current_load == 0.0
    assert needs_dump(robot) is False

    # Bước 3: sang (0, 3) -> trạm sạc, tự sạc đầy
    ev3 = step_robot(env, "R1", (0, 3))
    assert ev3["charged"] is True
    assert robot.battery == 10.0
    assert needs_charge(robot) is False


def test_nearest_station_and_needs_charge() -> None:
    robot = Robot(robot_id="R1", position=(0, 0), max_battery=100.0, battery=15.0)
    assert needs_charge(robot) is True
    assert nearest_station((0, 0), [(9, 9), (0, 3), (5, 5)]) == (0, 3)
    assert nearest_station((0, 0), []) is None


def test_dynamic_obstacles_stay_in_bounds_and_avoid_walls_and_robots() -> None:
    grid = [
        [0, 0, 1],
        [0, 0, 0],
        [1, 0, 0],
    ]
    robots = [Robot(robot_id="R1", position=(0, 0))]
    obstacles = [
        DynamicObstacle(obstacle_id="P1", kind="pedestrian", position=(1, 1)),
        DynamicObstacle(obstacle_id="V1", kind="vehicle", position=(1, 2), velocity=(1, 0)),
    ]
    env = ResidentialEnvironment(
        grid=grid, robots=robots, trash_nodes=[], dynamic_obstacles=obstacles
    )
    rng = random.Random(42)

    for _ in range(15):
        positions = step_dynamic_obstacles(env, rng=rng)
        assert len(positions) == 2
        for pos in positions:
            assert env.in_bounds(pos)
            assert env.grid[pos[0]][pos[1]] != CELL_WALL
            assert pos != robots[0].position


def test_block_and_unblock_cell() -> None:
    grid = [[0, 0], [0, 0]]
    env = ResidentialEnvironment(grid=grid, robots=[], trash_nodes=[])

    orig = block_cell_temporarily(env, (0, 1))
    assert orig == CELL_EMPTY
    assert env.is_passable((0, 1)) is False

    assert unblock_cell(env, (0, 1), orig) is True
    assert env.is_passable((0, 1)) is True
