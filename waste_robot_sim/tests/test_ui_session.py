"""
Unit test cho giao diện mô phỏng (Ngày 2 -> Ngày 10) - [Thành viên B - Duy].
Bao gồm:
- Khởi tạo SimulationSession, tải bản đồ, chuyển bản đồ, chọn mục tiêu, tốc độ, báo lỗi an toàn.
- Chạy và render headless Pygame đủ cả 6 nhóm (12 thuật toán).
- Kiểm thử 4 kịch bản edge-case Ngày 10:
  1. Nhiều robot cùng đi vào ngõ hẹp (deadlock).
  2. Điểm rác bị bao vây (unreachable).
  3. Robot hết pin giữa đường (out of battery).
  4. Rác vượt tải trọng (capacity exceeded).
"""

import os
from pathlib import Path

from core.environment import ResidentialEnvironment
from core.models import Robot, TrashNode
from ui.app import (
    ALL_ALGORITHMS,
    MAX_STEPS_PER_SECOND,
    MIN_STEPS_PER_SECOND,
    SimulationSession,
    build_sample_path,
)

MAPS_DIR = Path(__file__).resolve().parent.parent / "maps"


def test_session_discovers_and_loads_maps() -> None:
    session = SimulationSession(maps_dir=MAPS_DIR)
    assert len(session.map_paths) >= 3
    assert session.env is not None
    assert session.error_message is None
    assert session.active_robot is not None
    assert session.selected_target is not None
    assert session.last_result is not None
    assert session.last_result.found is True


def test_step_once_explores_and_moves_robot_to_target() -> None:
    session = SimulationSession(map_paths=[MAPS_DIR / "map_small_10x10.json"])
    assert session.env is not None
    assert session.active_robot is not None
    assert session.last_result is not None

    initial_pos = session.active_robot.position
    initial_battery = session.active_robot.battery
    target = session.selected_target
    assert target is not None

    max_ticks = len(session.last_result.visited_order) + len(session.last_result.path) + 5
    for _ in range(max_ticks):
        if not session.step_once():
            break

    assert session.active_robot.position == target
    if target != initial_pos:
        assert session.active_robot.battery < initial_battery
    assert session.status_message == "Reached Target"


def test_reset_restores_initial_robot_state() -> None:
    session = SimulationSession(map_paths=[MAPS_DIR / "map_small_10x10.json"])
    assert session.active_robot is not None
    initial_pos = session.active_robot.position
    initial_battery = session.active_robot.battery

    for _ in range(100):
        if not session.step_once():
            break

    session.reset_current_map()
    assert session.active_robot is not None
    assert session.active_robot.position == initial_pos
    assert session.active_robot.battery == initial_battery
    assert session.explored_step == 0
    assert session.path_step == 0
    assert session.is_playing is False


def test_next_map_cycles_cleanly() -> None:
    session = SimulationSession(maps_dir=MAPS_DIR)
    first_name = session.current_map_name
    session.next_map()
    assert session.env is not None
    assert session.current_map_name != first_name
    assert session.explored_step == 0
    assert session.path_step == 0


def test_select_target_valid_and_wall_ignored() -> None:
    session = SimulationSession(map_paths=[MAPS_DIR / "map_small_10x10.json"])
    assert session.env is not None

    prev_target = session.selected_target
    assert session.select_target((1, 1)) is False
    assert session.selected_target == prev_target

    assert session.select_target((0, 3)) is True
    assert session.selected_target == (0, 3)
    assert session.last_result is not None
    assert session.last_result.found is True
    assert session.last_result.path[-1] == (0, 3)


def test_speed_clamped_within_bounds() -> None:
    session = SimulationSession(map_paths=[MAPS_DIR / "map_small_10x10.json"])
    session.change_speed(-100)
    assert session.steps_per_second == MIN_STEPS_PER_SECOND
    session.change_speed(100)
    assert session.steps_per_second == MAX_STEPS_PER_SECOND


def test_malformed_map_sets_error_without_crash(tmp_path: Path) -> None:
    bad_map = tmp_path / "broken.json"
    bad_map.write_text("{not valid json", encoding="utf-8")

    session = SimulationSession(map_paths=[bad_map])
    assert session.env is None
    assert session.error_message is not None
    assert session.status_message == "Error"


def test_sample_path_valid_on_all_standard_maps() -> None:
    for map_file in sorted(MAPS_DIR.glob("*.json")):
        session = SimulationSession(map_paths=[map_file])
        assert session.env is not None
        assert session.active_robot is not None
        assert session.selected_target is not None
        res = build_sample_path(session.env, session.active_robot.position, session.selected_target)
        assert res.found is True
        assert res.path[0] == session.active_robot.position
        assert res.path[-1] == session.selected_target


def test_all_12_algorithms_run_and_step_cleanly_in_session() -> None:
    """Kiểm chứng cả 6 nhóm (12 thuật toán) chạy và step mượt trên cùng 1 SimulationSession."""
    for algo in ALL_ALGORITHMS:
        session = SimulationSession(
            map_paths=[MAPS_DIR / "map_small_10x10.json"],
            default_algorithm=algo,
        )
        assert session.selected_algorithm == algo
        assert session.error_message is None
        # Chạy 5 bước thử nghiệm cho mỗi thuật toán không được phát sinh lỗi
        for _ in range(5):
            session.step_once()


# === [Ngày 10] Kiểm thử 4 kịch bản Edge-Case trên giao diện & phiên mô phỏng ===


def test_edge_case_multi_robot_narrow_corridor_deadlock() -> None:
    """Edge-case 1: 2 robot đối đầu trong ngõ hẹp 1 ô -> phát hiện deadlock, không đè nhau."""
    # Ngõ hẹp 1x4: [T2(0,0)] - [R1(0,1)] - [R2(0,2)] - [T1(0,3)]
    # R1 chỉ chứa được T1 (đằng sau R2), R2 chỉ chứa được T2 (đằng sau R1) -> đối đầu trực diện
    grid = [[0, 0, 0, 0]]
    robots = [
        Robot(robot_id="R1", position=(0, 1), max_battery=50.0, max_capacity=5.0),
        Robot(robot_id="R2", position=(0, 2), max_battery=50.0, max_capacity=2.0),
    ]
    trash = [
        TrashNode(trash_id="T1", position=(0, 3), amount=5.0),
        TrashNode(trash_id="T2", position=(0, 0), amount=2.0),
    ]
    env = ResidentialEnvironment(grid=grid, robots=robots, trash_nodes=trash)
    session = SimulationSession(env=env, default_algorithm="CSP-ForwardChecking")

    assert session.last_allocation is not None
    assert session.last_allocation.feasible is True

    for _ in range(5):
        if not session.step_once():
            break

    # Hai robot không bao giờ đè lên cùng 1 ô và phiên dừng an toàn báo Deadlock Detected
    assert env.robots["R1"].position != env.robots["R2"].position
    assert session.status_message == "Deadlock Detected"
    assert session.is_playing is False


def test_edge_case_surrounded_trash_unreachable() -> None:
    """Edge-case 2: Điểm rác bị tường bao vây kín -> không crash, báo No Path / Unreachable."""
    grid = [
        [0, 0, 1, 1, 1],
        [0, 0, 1, 0, 1],
        [0, 0, 1, 1, 1],
    ]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0))],
        trash_nodes=[TrashNode(trash_id="T1", position=(1, 3), amount=1.0)],
    )

    for algo in ("A*", "BFS", "DFS", "Greedy", "Online-Replanning"):
        session = SimulationSession(env=env, default_algorithm=algo)
        assert session.last_result is not None
        assert session.last_result.found is False
        assert session.status_message == "No Path Found"

    # Partially-Observable: robot đi lại gần mới phát hiện kín tường rồi dừng báo No Path Found
    session_po = SimulationSession(env=env, default_algorithm="Partially-Observable")
    for _ in range(15):
        if not session_po.step_once():
            break
    assert session_po.last_result is not None
    assert session_po.last_result.found is False
    assert session_po.status_message == "No Path Found"

    for algo in ("Hill-Climbing", "Simulated Annealing"):
        session = SimulationSession(env=env, default_algorithm=algo)
        assert session.status_message == "Unreachable Trash"


def test_edge_case_robot_runs_out_of_battery_mid_route() -> None:
    """Edge-case 3: Robot hết pin giữa đường -> dừng đúng lúc với battery >= 0 và báo Out of Battery."""
    grid = [[0] * 10]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0), max_battery=10.0, battery=2.0)],
        trash_nodes=[TrashNode(trash_id="T1", position=(0, 9), amount=1.0)],
    )
    session = SimulationSession(env=env, default_algorithm="A*")

    for _ in range(40):
        if not session.step_once():
            break

    assert env.robots["R1"].battery == 0.0
    assert env.robots["R1"].position == (0, 2)
    assert session.status_message == "Out of Battery"
    assert session.is_playing is False


def test_edge_case_trash_exceeds_robot_capacity() -> None:
    """Edge-case 4: Rác vượt tải trọng -> không tràn current_load và CSP báo Infeasible."""
    grid = [[0, 0, 0]]
    env = ResidentialEnvironment(
        grid=grid,
        robots=[Robot(robot_id="R1", position=(0, 0), max_battery=50.0, max_capacity=2.0)],
        trash_nodes=[TrashNode(trash_id="T1", position=(0, 2), amount=5.0)],
    )

    # 1. Ở chế độ tìm đường: robot đi tới điểm rác nhưng không gom quá tải trọng
    session_astar = SimulationSession(env=env, default_algorithm="A*")
    for _ in range(20):
        if not session_astar.step_once():
            break
    assert env.robots["R1"].current_load <= env.robots["R1"].max_capacity
    assert env.trash_nodes["T1"].collected is False

    # 2. Ở chế độ CSP: cả Backtracking và Forward Checking đều báo Infeasible rõ ràng
    for csp_algo in ("CSP-Backtracking", "CSP-ForwardChecking"):
        session_csp = SimulationSession(env=env, default_algorithm=csp_algo)
        assert session_csp.last_allocation is not None
        assert session_csp.last_allocation.feasible is False
        assert session_csp.status_message == "Infeasible"


def test_headless_pygame_renderer_all_maps_and_all_groups() -> None:
    """Kiểm tra SimulationRenderer vẽ sạch toàn bộ bản đồ chuẩn và đại diện đủ 6 nhóm AI."""
    try:
        import pygame
    except ImportError:
        return

    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    pygame.init()
    try:
        from ui.controls import build_algorithm_buttons, build_playback_buttons
        from ui.renderer import SimulationRenderer

        surface = pygame.Surface((1140, 780))
        renderer = SimulationRenderer(window_width=1140, window_height=780, sidebar_width=360)
        session = SimulationSession(maps_dir=MAPS_DIR)
        sx = 1140 - 360 + 14
        sw = 360 - 28
        buttons = build_algorithm_buttons(
            sx, renderer.ALGO_BUTTONS_Y, sw, session.select_algorithm
        ) + build_playback_buttons(
            sx,
            renderer.PLAYBACK_BUTTONS_Y,
            sw,
            session.toggle_play,
            session.step_once,
            session.reset_current_map,
            session.next_map,
            lambda: session.change_speed(-2),
            lambda: session.change_speed(2),
        )

        # Render tất cả các bản đồ
        for idx in range(len(session.map_paths)):
            session.load_map(idx)
            session.step_once()
            renderer.render(surface, session.env, session=session, buttons=buttons)
            pos = renderer.pixel_to_grid(
                renderer.grid_origin_x + 2, renderer.grid_origin_y + 2, session.env
            )
            assert pos == (0, 0)

        # Render đủ 12 thuật toán của 6 nhóm trên map 10x10
        session.load_map(0)
        for algo in ALL_ALGORITHMS:
            session.select_algorithm(algo)
            session.step_once()
            renderer.render(surface, session.env, session=session, buttons=buttons)
    finally:
        pygame.quit()
