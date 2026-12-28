"""
Unit test cho Nhóm 6: Adversarial Search (Alpha-Beta Pruning & Expectimax)
Phân công:
- [Thành viên A - Tuấn]: test cho choose_move_alpha_beta (đã cài đặt)
- [Thành viên B - Duy]:  bổ sung test cho choose_move_expectimax sau khi cài xong
"""

from algorithms.adversarial import choose_move_alpha_beta, choose_move_expectimax
from core.environment import ResidentialEnvironment
from core.models import DynamicObstacle, Robot


def test_alpha_beta_moves_toward_goal_safely() -> None:
    grid = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
        dynamic_obstacles=[DynamicObstacle(obstacle_id="V1", kind="vehicle", position=(2, 3))],
    )

    nxt = choose_move_alpha_beta(env, "R1", (0, 3), depth=3)
    assert env.is_passable(nxt, include_dynamic=True)
    # Bước đi phải tiến gần đích (0, 3) hơn hoặc bằng
    assert abs(nxt[0] - 0) + abs(nxt[1] - 3) < 3


def test_alpha_beta_avoids_colliding_with_adjacent_obstacle() -> None:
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

    nxt = choose_move_alpha_beta(env, "R1", (0, 2), depth=3)
    assert nxt != (0, 1)
    assert env.is_passable(nxt, include_dynamic=True)


def test_alpha_beta_stays_put_when_trapped() -> None:
    grid = [
        [0, 1],
        [1, 0],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
    )

    nxt = choose_move_alpha_beta(env, "R1", (1, 1), depth=3)
    assert nxt == (0, 0)


def test_alpha_beta_already_at_goal() -> None:
    grid = [[0, 0], [0, 0]]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(1, 1))],
        trash_nodes=[],
    )

    assert choose_move_alpha_beta(env, "R1", (1, 1), depth=3) == (1, 1)


# === [Thành viên B - Duy] Unit tests cho Expectimax ===


def test_expectimax_moves_toward_goal_safely() -> None:
    grid = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
        dynamic_obstacles=[DynamicObstacle(obstacle_id="V1", kind="vehicle", position=(2, 3))],
    )

    nxt = choose_move_expectimax(env, "R1", (0, 3), depth=3)
    assert env.is_passable(nxt, include_dynamic=True)
    assert abs(nxt[0] - 0) + abs(nxt[1] - 3) < 3


def test_expectimax_avoids_colliding_with_adjacent_obstacle() -> None:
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

    nxt = choose_move_expectimax(env, "R1", (0, 2), depth=3)
    assert nxt != (0, 1)
    assert env.is_passable(nxt, include_dynamic=True)


def test_expectimax_and_alpha_beta_safe_comparison() -> None:
    # Cả Alpha-Beta lẫn Expectimax đều phải chọn nước đi hợp lệ, không va chạm vật cản
    grid = [[0] * 5 for _ in range(4)]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
        dynamic_obstacles=[DynamicObstacle(obstacle_id="P1", kind="pedestrian", position=(1, 1))],
    )

    move_ab = choose_move_alpha_beta(env, "R1", (3, 4), depth=3)
    move_ex = choose_move_expectimax(env, "R1", (3, 4), depth=3)

    assert env.is_passable(move_ab, include_dynamic=True)
    assert env.is_passable(move_ex, include_dynamic=True)
    assert move_ab != (1, 1)
    assert move_ex != (1, 1)


def test_expectimax_trapped_and_already_at_goal() -> None:
    grid = [
        [0, 1],
        [1, 0],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[],
    )
    assert choose_move_expectimax(env, "R1", (1, 1), depth=3) == (0, 0)

    env.robots["R1"].position = (1, 1)
    assert choose_move_expectimax(env, "R1", (1, 1), depth=3) == (1, 1)
