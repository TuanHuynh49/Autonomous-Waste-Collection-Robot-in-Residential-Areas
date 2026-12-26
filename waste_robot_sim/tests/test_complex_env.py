"""
Unit test cho Nhóm 5: Complex Environment (Online Re-planning & Partially Observable)
Phân công:
- [Thành viên A - Tuấn]: test cho online_replan_step (đã cài đặt)
- [Thành viên B - Duy]:  bổ sung test cho partially_observable_step sau khi cài xong
"""

from algorithms.complex_env import online_replan_step
from core.dynamic_sim import block_cell_temporarily
from core.environment import ResidentialEnvironment
from core.models import DynamicObstacle, Robot


def test_online_replan_keeps_clear_path_without_replanning() -> None:
    grid = [
        [0, 0, 0],
        [0, 0, 0],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
    )
    old_path = [(0, 0), (0, 1), (0, 2)]

    result = online_replan_step(env, "R1", (0, 2), current_path=old_path)
    assert result.found is True
    assert result.path == old_path
    assert result.metadata["replan_count"] == 0


def test_online_replan_detours_around_dynamic_obstacle() -> None:
    # Đường thẳng hàng 0 bị người đi bộ chặn tại (0, 1) -> phải đi vòng xuống hàng 1
    grid = [
        [0, 0, 0],
        [0, 0, 0],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
        dynamic_obstacles=[DynamicObstacle(obstacle_id="P1", kind="pedestrian", position=(0, 1))],
    )
    old_path = [(0, 0), (0, 1), (0, 2)]

    result = online_replan_step(env, "R1", (0, 2), current_path=old_path)
    assert result.found is True
    assert (0, 1) not in result.path
    assert result.path[0] == (0, 0)
    assert result.path[-1] == (0, 2)
    assert result.metadata["replan_count"] == 1


def test_online_replan_detours_around_temporarily_blocked_road() -> None:
    grid = [
        [0, 0, 0],
        [0, 0, 0],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
    )
    block_cell_temporarily(env, (0, 1))

    result = online_replan_step(env, "R1", (0, 2))
    assert result.found is True
    assert (0, 1) not in result.path
    assert result.metadata["replan_count"] == 1


def test_online_replan_returns_not_found_when_completely_blocked() -> None:
    grid = [
        [0, 1, 0],
        [0, 1, 0],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
    )

    result = online_replan_step(env, "R1", (0, 2))
    assert result.found is False
    assert result.path == []
    assert result.metadata["replan_count"] == 1
