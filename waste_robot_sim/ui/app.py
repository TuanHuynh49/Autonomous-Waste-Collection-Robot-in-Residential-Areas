"""
Ứng dụng mô phỏng chính (Pygame Main Loop & SimulationSession) tích hợp đủ 6 nhóm (12 thuật toán).
Người phụ trách: [Thành viên B - Duy]
Lịch trình: Ngày 2 - Ngày 10 (Tích hợp đầy đủ 6 nhóm AI & xử lý edge-cases).
"""

from collections import deque
from pathlib import Path
import random
import time
from typing import Dict, List, Optional, Sequence

from algorithms.adversarial import choose_move_alpha_beta, choose_move_expectimax
from algorithms.complex_env import online_replan_step, partially_observable_step
from algorithms.complex_env.partially_observable import create_unknown_grid
from algorithms.csp import allocate_backtracking, allocate_forward_checking
from algorithms.informed import a_star, greedy_best_first
from algorithms.local_search import hill_climbing, simulated_annealing
from algorithms.uninformed import bfs, dfs
from core.config import (
    CELL_CHARGE,
    CELL_DUMP,
    CELL_EMPTY,
    DEFAULT_BATTERY_COST_PER_STEP,
)
from core.dynamic_sim import step_dynamic_obstacles
from core.environment import ResidentialEnvironment, generate_random_environment
from core.interfaces import AllocationResult, OptimizationResult, Position, SearchResult
from core.models import DynamicObstacle, Robot

MAPS_DIR = Path(__file__).resolve().parent.parent / "maps"
MIN_STEPS_PER_SECOND = 2
MAX_STEPS_PER_SECOND = 30
DEFAULT_STEPS_PER_SECOND = 8

STATIC_SEARCH_ALGOS = {
    "BFS": bfs,
    "DFS": dfs,
    "Greedy": greedy_best_first,
    "A*": a_star,
}
LOCAL_SEARCH_ALGOS = {
    "Hill-Climbing": hill_climbing,
    "Simulated Annealing": simulated_annealing,
}
CSP_ALGOS = {
    "CSP-Backtracking": allocate_backtracking,
    "CSP-ForwardChecking": allocate_forward_checking,
}
COMPLEX_ALGOS = {"Online-Replanning", "Partially-Observable"}
ADVERSARIAL_ALGOS = {
    "Alpha-Beta": choose_move_alpha_beta,
    "Expectimax": choose_move_expectimax,
}

ALL_ALGORITHMS: List[str] = [
    "BFS",
    "DFS",
    "Greedy",
    "A*",
    "Hill-Climbing",
    "Simulated Annealing",
    "CSP-Backtracking",
    "CSP-ForwardChecking",
    "Online-Replanning",
    "Partially-Observable",
    "Alpha-Beta",
    "Expectimax",
]


def build_sample_path(
    env: ResidentialEnvironment, start: Position, goal: Position
) -> SearchResult:
    """Tạo đường đi mẫu 4 hướng hợp lệ từ start đến goal."""
    t0 = time.perf_counter()
    if not env.is_passable(start, include_dynamic=False) or not env.is_passable(
        goal, include_dynamic=False
    ):
        return SearchResult(
            algorithm="Sample Path",
            found=False,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )
    if start == goal:
        return SearchResult(
            algorithm="Sample Path",
            found=True,
            path=[start],
            visited_order=[start],
            path_cost=0.0,
            nodes_expanded=1,
            runtime_ms=(time.perf_counter() - t0) * 1000.0,
        )
    frontier = deque([start])
    parent: Dict[Position, Optional[Position]] = {start: None}
    visited_order: List[Position] = []
    while frontier:
        current = frontier.popleft()
        visited_order.append(current)
        if current == goal:
            path: List[Position] = []
            node: Optional[Position] = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            cost = sum(env.step_cost(cell) for cell in path[1:])
            return SearchResult(
                algorithm="Sample Path",
                found=True,
                path=path,
                visited_order=visited_order,
                path_cost=cost,
                nodes_expanded=len(visited_order),
                runtime_ms=(time.perf_counter() - t0) * 1000.0,
            )
        for nxt in env.get_neighbors(current, include_dynamic=False):
            if nxt not in parent:
                parent[nxt] = current
                frontier.append(nxt)
    return SearchResult(
        algorithm="Sample Path",
        found=False,
        visited_order=visited_order,
        nodes_expanded=len(visited_order),
        runtime_ms=(time.perf_counter() - t0) * 1000.0,
    )


class SimulationSession:
    """
    Quản lý toàn bộ trạng thái phiên mô phỏng cho đủ 6 nhóm (12 thuật toán) AI.
    Tách biệt hoàn toàn khỏi vòng lặp Pygame để unit test chạy headless 100%.
    """

    def __init__(
        self,
        maps_dir: Optional[Path] = None,
        map_paths: Optional[Sequence[Path]] = None,
        env: Optional[ResidentialEnvironment] = None,
        default_algorithm: str = "A*",
        seed: int = 42,
        auto_mission: bool = False,
        dynamic_env: bool = False,
    ) -> None:
        self._seed = seed
        self.rng = random.Random(seed)
        self.auto_mission: bool = auto_mission
        self.dynamic_env: bool = dynamic_env

        if map_paths is not None:
            self.map_paths: List[Path] = [Path(p) for p in map_paths]
        elif env is None:
            target_dir = Path(maps_dir) if maps_dir is not None else MAPS_DIR
            raw_paths = list(target_dir.glob("*.json")) if target_dir.exists() else []
            order_rank = {"small": 0, "medium": 1, "large": 2}
            self.map_paths = sorted(
                raw_paths,
                key=lambda p: (
                    next((v for k, v in order_rank.items() if k in p.name.lower()), 99),
                    p.name.lower(),
                ),
            )
        else:
            self.map_paths = []

        self.current_map_index: int = 0
        self.custom_map_name: Optional[str] = None
        self.custom_pedestrians: Optional[int] = None
        self.custom_vehicles: Optional[int] = None
        self.env: Optional[ResidentialEnvironment] = None
        self.active_robot_id: Optional[str] = None
        self.selected_target: Optional[Position] = None
        self.selected_algorithm: str = (
            default_algorithm if default_algorithm in ALL_ALGORITHMS else "A*"
        )

        self.last_result: Optional[SearchResult] = None
        self.last_optimization: Optional[OptimizationResult] = None
        self.last_allocation: Optional[AllocationResult] = None
        self.known_grid: Optional[List[List[int]]] = None
        self.traveled_path: List[Position] = []
        self.total_distance: float = 0.0
        self.replan_total: int = 0

        # Hàng đợi đường đi từng robot khi chạy chế độ CSP nhiều robot
        self._csp_robot_paths: Dict[str, List[Position]] = {}
        self._deadlock_ticks: int = 0
        self.prev_robot_positions: Dict[str, Position] = {}
        self.prev_obstacle_positions: Dict[str, Position] = {}
        self.move_tick: int = 0

        self.explored_step: int = 0
        self.path_step: int = 0
        self.is_playing: bool = False
        self.steps_per_second: int = DEFAULT_STEPS_PER_SECOND
        self.status_message: str = "Ready"
        self.error_message: Optional[str] = None

        if env is not None:
            self._attach_environment(env)
        elif self.map_paths:
            self.load_map(0)
        else:
            self.error_message = "No map JSON files found in maps/ directory."
            self.status_message = "Error"

    @property
    def current_map_name(self) -> str:
        if self.custom_map_name is not None:
            return self.custom_map_name
        if not self.map_paths or not (0 <= self.current_map_index < len(self.map_paths)):
            return "Custom" if self.env is not None else "None"
        return self.map_paths[self.current_map_index].stem

    @property
    def active_robot(self) -> Optional[Robot]:
        if self.env is None or self.active_robot_id is None:
            return None
        return self.env.robots.get(self.active_robot_id)

    def _attach_environment(self, env: ResidentialEnvironment) -> None:
        """Gắn 1 ResidentialEnvironment vào phiên chạy và khởi tạo thuật toán hiện tại."""
        self.env = env
        self.error_message = None
        self.active_robot_id = next(iter(env.robots.keys()), None)
        self.selected_target = next(
            (t.position for t in env.trash_nodes.values() if not t.collected), None
        )
        self.rng = random.Random(self._seed)
        self.run_selected_algorithm()

    def load_map(self, index: int) -> bool:
        """Tải bản đồ JSON theo chỉ số; xử lý lỗi an toàn để không crash ứng dụng."""
        if not self.map_paths:
            self.env = None
            self.error_message = "No map JSON files available."
            self.status_message = "Error"
            return False

        self.current_map_index = index % len(self.map_paths)
        self.custom_map_name = None
        map_path = self.map_paths[self.current_map_index]

        self._clear_run_state()
        self.error_message = None

        try:
            env = ResidentialEnvironment.from_json(map_path)
        except (FileNotFoundError, ValueError, KeyError, OSError) as exc:
            self.env = None
            self.active_robot_id = None
            self.selected_target = None
            self.error_message = f"{map_path.name}: {exc}"
            self.status_message = "Error"
            return False

        self._attach_environment(env)
        return True

    def _clear_run_state(self) -> None:
        self.is_playing = False
        self.last_result = None
        self.last_optimization = None
        self.last_allocation = None
        self.known_grid = None
        self.traveled_path = []
        self.total_distance = 0.0
        self.replan_total = 0
        self._csp_robot_paths = {}
        self._deadlock_ticks = 0
        self.prev_robot_positions = {}
        self.prev_obstacle_positions = {}
        self.explored_step = 0
        self.path_step = 0

    def select_algorithm(self, algo_name: str) -> bool:
        """Chuyển thuật toán sang 1 trong 12 thuật toán thuộc 6 nhóm và chạy ngay."""
        if algo_name not in ALL_ALGORITHMS:
            return False
        self.selected_algorithm = algo_name
        self.run_selected_algorithm()
        return True

    def run_selected_algorithm(self) -> None:
        """Chạy thuật toán đang chọn để chuẩn bị lộ trình/phân công cho phiên mô phỏng."""
        self._clear_run_state()
        if self.env is None:
            self.status_message = "Error" if self.error_message else "Ready"
            return

        robot = self.active_robot
        if robot is not None:
            self.traveled_path = [robot.position]

        algo = self.selected_algorithm

        # Nhóm 1 & 2: Uninformed (BFS, DFS) & Informed (Greedy, A*)
        if algo in STATIC_SEARCH_ALGOS:
            if robot is None or self.selected_target is None:
                self.status_message = "Ready"
                return
            result = STATIC_SEARCH_ALGOS[algo](self.env, robot.position, self.selected_target)
            self.last_result = result
            self.status_message = "Path Found" if result.found else "No Path Found"
            return

        # Nhóm 3: Local Search (Hill-Climbing, Simulated Annealing)
        if algo in LOCAL_SEARCH_ALGOS:
            if robot is None:
                self.status_message = "Ready"
                return
            uncollected = [
                tid for tid, t in self.env.trash_nodes.items() if not t.collected
            ]
            opt = LOCAL_SEARCH_ALGOS[algo](self.env, robot.robot_id, uncollected)
            self.last_optimization = opt
            combined_path, found = self._stitch_tour_path(
                robot.position, opt.visit_order, robot=robot
            )
            self.last_result = SearchResult(
                algorithm=opt.algorithm,
                found=found,
                path=combined_path,
                visited_order=[],
                path_cost=opt.total_cost if found else 0.0,
                nodes_expanded=opt.iterations,
                runtime_ms=opt.runtime_ms,
            )
            self.status_message = "Tour Ready" if found else "Unreachable Trash"
            return

        # Nhóm 4: CSP (Backtracking, Forward Checking)
        if algo in CSP_ALGOS:
            alloc = CSP_ALGOS[algo](self.env)
            self.last_allocation = alloc
            if not alloc.feasible:
                self.status_message = "Infeasible"
                return
            for rid, tids in alloc.assignments.items():
                if rid in self.env.robots:
                    self.env.robots[rid].assigned_trash_ids = list(tids)
                    tour_path, ok = self._stitch_tour_path(
                        self.env.robots[rid].position, tids, robot=self.env.robots[rid]
                    )
                    self._csp_robot_paths[rid] = tour_path if ok else []
            self.status_message = f"Feasible (BT={alloc.backtracks})"
            return

        # Nhóm 5: Complex Environment (Online Re-planning, Partially Observable)
        if algo == "Online-Replanning":
            if robot is None or self.selected_target is None:
                self.status_message = "Ready"
                return
            res = online_replan_step(self.env, robot.robot_id, self.selected_target)
            self.last_result = res
            self.explored_step = len(res.visited_order)
            self.replan_total = int(res.metadata.get("replan_count", 0))
            self.status_message = "Online Ready" if res.found else "No Path Found"
            return

        if algo == "Partially-Observable":
            if robot is None or self.selected_target is None:
                self.status_message = "Ready"
                return
            self.known_grid = create_unknown_grid(self.env)
            res = partially_observable_step(
                self.env, robot.robot_id, self.selected_target, self.known_grid
            )
            self.last_result = res
            self.explored_step = len(res.visited_order)
            self.status_message = "Exploring (PO)" if res.found else "No Path Found"
            return

        # Nhóm 6: Adversarial Search (Alpha-Beta, Expectimax)
        if algo in ADVERSARIAL_ALGOS:
            self.status_message = f"{algo} Ready"

    def _stitch_tour_path(
        self, start: Position, trash_ids: List[str], robot: Optional[Robot] = None
    ) -> tuple:
        """
        Nối các đoạn đường A* hoàn chỉnh cho ca thu gom rác:
        - Ghé qua từng điểm rác trong trash_ids.
        - Tự ghé trạm tập kết (CELL_DUMP) giữa chừng nếu sắp đầy thùng rác.
        - Tự ghé trạm sạc (CELL_CHARGE) giữa chừng nếu pin sắp cạn.
        - Sau khi gom xong hết rác -> về trạm tập kết đổ nốt rác -> về trạm sạc kết thúc ca.
        """
        if self.env is None:
            return [], False
        if not trash_ids:
            return [start], True

        full_path: List[Position] = [start]
        cur = start
        sim_load = robot.current_load if robot is not None else 0.0
        max_cap = robot.max_capacity if robot is not None else float("inf")
        sim_bat = robot.battery if robot is not None else float("inf")
        max_bat = robot.max_battery if robot is not None else float("inf")

        def _nearest(pos: Position, stations: List[Position]) -> Optional[Position]:
            if not stations:
                return None
            return min(stations, key=lambda s: abs(pos[0] - s[0]) + abs(pos[1] - s[1]))

        def _append_leg(target_pos: Position) -> bool:
            nonlocal cur, sim_bat
            if cur == target_pos:
                return True
            seg = a_star(self.env, cur, target_pos)
            if not seg.found:
                return False
            full_path.extend(seg.path[1:])
            sim_bat = max(0.0, sim_bat - (len(seg.path) - 1) * DEFAULT_BATTERY_COST_PER_STEP)
            cur = target_pos
            return True

        dumps = self.env.dump_stations
        charges = self.env.charge_stations

        for tid in trash_ids:
            node = self.env.trash_nodes.get(tid)
            if node is None:
                continue

            # Nếu thùng rác sắp vượt dung tích -> ghé điểm tập kết đổ rác trước
            if sim_load + node.amount > max_cap and dumps:
                dump_pos = _nearest(cur, dumps)
                if dump_pos is not None and _append_leg(dump_pos):
                    sim_load = 0.0

            # Nếu pin yếu trước khi đi điểm tiếp theo -> ghé trạm sạc trước
            est_dist = abs(cur[0] - node.position[0]) + abs(cur[1] - node.position[1])
            if charges and sim_bat < max(0.2 * max_bat, (est_dist + 4) * DEFAULT_BATTERY_COST_PER_STEP):
                chg_pos = _nearest(cur, charges)
                if chg_pos is not None and _append_leg(chg_pos):
                    sim_bat = max_bat

            if not _append_leg(node.position):
                return [], False
            sim_load += node.amount

        # Cuối ca: vận chuyển toàn bộ rác còn lại về điểm tập kết gần nhất
        if sim_load > 0.0 and dumps:
            dump_pos = _nearest(cur, dumps)
            if dump_pos is not None and _append_leg(dump_pos):
                sim_load = 0.0

        # Sau khi đổ rác xong: quay về trạm sạc gần nhất kết thúc nhiệm vụ
        if charges:
            chg_pos = _nearest(cur, charges)
            if chg_pos is not None:
                _append_leg(chg_pos)

        return full_path, True

    def select_target(self, pos: Position) -> bool:
        """Đổi ô mục tiêu khi click chuột trái lên 1 ô đi được trên lưới."""
        if self.env is None or not self.env.is_passable(pos, include_dynamic=False):
            return False
        self.selected_target = pos
        self.run_selected_algorithm()
        return True

    def toggle_play(self) -> None:
        """Bật / tạm dừng chế độ chạy tự động từng bước."""
        if self.env is None:
            return
        if self.status_message in ("Reached Target", "Completed", "Mission Complete", "Out of Battery", "Deadlock Detected"):
            self.reset_current_map()
        self.is_playing = not self.is_playing
        self.status_message = "Running" if self.is_playing else "Paused"

    def snapshot_positions(self) -> None:
        """Lưu vị trí trước bước di chuyển để renderer nội suy mượt 60 FPS."""
        if self.env is None:
            self.prev_robot_positions = {}
            self.prev_obstacle_positions = {}
            return
        self.prev_robot_positions = {
            rid: r.position for rid, r in self.env.robots.items()
        }
        self.prev_obstacle_positions = {
            obs.obstacle_id: obs.position for obs in self.env.dynamic_obstacles
        }

    def step_once(self) -> bool:
        """Thực hiện đúng 1 bước mô phỏng cho thuật toán đang chọn."""
        if self.env is None:
            return False
        self.snapshot_positions()

        algo = self.selected_algorithm

        if algo in STATIC_SEARCH_ALGOS or algo in LOCAL_SEARCH_ALGOS:
            moved = self._step_static_or_tour()
        elif algo in CSP_ALGOS:
            moved = self._step_csp_multi_robot()
        elif algo in COMPLEX_ALGOS:
            moved = self._step_complex_env()
        elif algo in ADVERSARIAL_ALGOS:
            moved = self._step_adversarial()
        else:
            moved = False

        if self.env is not None:
            robot_changed = any(
                self.prev_robot_positions.get(rid) != r.position
                for rid, r in self.env.robots.items()
            )
            obs_changed = any(
                self.prev_obstacle_positions.get(obs.obstacle_id) != obs.position
                for obs in self.env.dynamic_obstacles
            )
            if robot_changed or obs_changed:
                self.move_tick += 1

        return moved

    def _step_static_or_tour(self) -> bool:
        robot = self.active_robot
        if robot is None or self.last_result is None:
            return False

        res = self.last_result

        # Pha A: Mở rộng từng ô sóng duyệt
        if self.explored_step < len(res.visited_order):
            self.explored_step += 1
            if not self.is_playing:
                self.status_message = "Stepping (Explore)"
            return True

        if not res.found or not res.path:
            self.is_playing = False
            self.status_message = "No Path Found"
            return False

        # Pha B: Di chuyển robot từng bước dọc theo lộ trình
        if self.path_step + 1 < len(res.path):
            if robot.battery < DEFAULT_BATTERY_COST_PER_STEP:
                self.is_playing = False
                self.status_message = "Out of Battery"
                return False

            next_pos = res.path[self.path_step + 1]
            # Trong môi trường động: nếu có người/xe đứng chắn ô kế tiếp -> robot nhường đường an toàn
            if self.dynamic_env and self.env is not None:
                if any(obs.position == next_pos for obs in self.env.dynamic_obstacles):
                    step_dynamic_obstacles(self.env, rng=self.rng)
                    self.status_message = "Yielding Obstacle"
                    return True

            self.path_step += 1
            self._move_robot_and_interact(robot, next_pos)

            if self.dynamic_env and self.env is not None:
                step_dynamic_obstacles(self.env, rng=self.rng)

            if self.path_step + 1 >= len(res.path):
                if self.auto_mission and self.selected_algorithm in STATIC_SEARCH_ALGOS:
                    if self._advance_full_mission_target(robot):
                        return True
                self.is_playing = False
                self.status_message = (
                    "Mission Complete" if self.auto_mission else "Reached Target"
                )
            elif not self.is_playing:
                self.status_message = "Stepping (Move)"
            return True

        if self.auto_mission and self.selected_algorithm in STATIC_SEARCH_ALGOS:
            if self._advance_full_mission_target(robot):
                return True

        self.is_playing = False
        self.status_message = (
            "Mission Complete" if self.auto_mission else "Reached Target"
        )
        return False

    def _advance_full_mission_target(self, robot: Robot) -> bool:
        """
        Chế độ Full Mission: sau khi tới 1 mục tiêu, tự động chuyển sang mục tiêu kế tiếp:
        1. Pin yếu -> Trạm sạc gần nhất.
        2. Còn rác chưa gom -> Điểm rác gần nhất (nếu sắp đầy thùng -> về trạm tập kết D trước).
        3. Hết rác nhưng còn rác trên xe -> Điểm tập kết D gần nhất.
        4. Hết rác & thùng rỗng -> Về trạm sạc C gần nhất để hoàn tất ca.
        """
        if self.env is None:
            return False

        def _nearest(pos: Position, pts: List[Position]) -> Optional[Position]:
            if not pts:
                return None
            return min(pts, key=lambda p: abs(pos[0] - p[0]) + abs(pos[1] - p[1]))

        dumps = self.env.dump_stations
        charges = self.env.charge_stations
        uncollected = [t for t in self.env.trash_nodes.values() if not t.collected]

        next_target: Optional[Position] = None

        if robot.is_low_battery and charges and robot.position not in charges:
            next_target = _nearest(robot.position, charges)
        elif uncollected:
            nearest_trash = min(
                uncollected,
                key=lambda t: abs(robot.position[0] - t.position[0])
                + abs(robot.position[1] - t.position[1]),
            )
            if (
                robot.is_full or robot.current_load + nearest_trash.amount > robot.max_capacity
            ) and dumps:
                next_target = _nearest(robot.position, dumps)
            else:
                next_target = nearest_trash.position
        elif robot.current_load > 0.0 and dumps:
            next_target = _nearest(robot.position, dumps)
        elif charges and robot.position not in charges:
            next_target = _nearest(robot.position, charges)

        if next_target is None or next_target == robot.position:
            return False

        self.selected_target = next_target
        algo = self.selected_algorithm

        # Giữ nguyên is_playing, traveled_path, total_distance, known_grid và prev_*_positions
        # để robot chuyển mượt sang chặng tiếp theo mà không bị dừng hay mất vệt đường đã đi
        if algo in STATIC_SEARCH_ALGOS:
            result = STATIC_SEARCH_ALGOS[algo](self.env, robot.position, self.selected_target)
            self.last_result = result
            self.explored_step = 0
            self.path_step = 0
            if not result.found:
                return False
        elif algo == "Online-Replanning":
            res = online_replan_step(self.env, robot.robot_id, self.selected_target)
            self.last_result = res
            self.explored_step = len(res.visited_order)
            self.replan_total += int(res.metadata.get("replan_count", 0))
            if not res.found:
                return False
        elif algo == "Partially-Observable":
            if self.known_grid is None:
                self.known_grid = create_unknown_grid(self.env)
            res = partially_observable_step(
                self.env, robot.robot_id, self.selected_target, self.known_grid
            )
            self.last_result = res
            self.explored_step = len(res.visited_order)
            if not res.found:
                return False
        elif algo in ADVERSARIAL_ALGOS:
            pass
        else:
            return False

        self.status_message = "Running" if self.is_playing else "Next Goal Ready"
        return True

    def toggle_auto_mission(self) -> None:
        """Bật/tắt chế độ Full Mission (tự gom hết rác -> đổ rác -> về sạc)."""
        self.auto_mission = not self.auto_mission
        self.status_message = "Full Mission ON" if self.auto_mission else "1-Target Mode"

    def _step_csp_multi_robot(self) -> bool:
        """Di chuyển đồng thời các robot theo kết quả phân công CSP (có phát hiện deadlock ngõ hẹp)."""
        if self.env is None or self.last_allocation is None or not self.last_allocation.feasible:
            self.is_playing = False
            return False

        any_remaining = False
        any_moved = False
        occupied = {r.position for r in self.env.robots.values()}
        dyn_positions = (
            {obs.position for obs in self.env.dynamic_obstacles}
            if self.dynamic_env
            else set()
        )

        for rid, path in self._csp_robot_paths.items():
            robot = self.env.robots.get(rid)
            if robot is None or len(path) <= 1:
                continue
            any_remaining = True

            if robot.battery < DEFAULT_BATTERY_COST_PER_STEP:
                continue

            next_pos = path[1]
            # Nếu ô cuối là trạm sạc mà đồng đội đã đỗ sẵn trên đó -> coi như hoàn thành ca tránh deadlock
            if (
                len(path) == 2
                and next_pos in self.env.charge_stations
                and next_pos in occupied
            ):
                self._csp_robot_paths[rid] = [robot.position]
                continue

            # Chống đè nhau giữa 2 robot hoặc va chạm vật cản động
            if next_pos in occupied or next_pos in dyn_positions:
                continue

            occupied.discard(robot.position)
            self._move_robot_and_interact(robot, next_pos)
            occupied.add(robot.position)
            self._csp_robot_paths[rid] = path[1:]
            any_moved = True

        if self.dynamic_env:
            step_dynamic_obstacles(self.env, rng=self.rng)

        if not any_remaining:
            self.is_playing = False
            self.status_message = "Completed"
            return False

        if not any_moved:
            self._deadlock_ticks += 1
            if self._deadlock_ticks >= 2:
                self.is_playing = False
                # Kiểm tra xem có phải hết pin tất cả không
                if all(r.battery < DEFAULT_BATTERY_COST_PER_STEP for r in self.env.robots.values()):
                    self.status_message = "Out of Battery"
                else:
                    self.status_message = "Deadlock Detected"
                return False
            return True

        self._deadlock_ticks = 0
        if not self.is_playing:
            self.status_message = "Stepping (CSP)"
        return True

    def _step_complex_env(self) -> bool:
        """Thực hiện 1 bước trong môi trường động (Online Re-planning / Partially Observable)."""
        robot = self.active_robot
        if self.env is None or robot is None or self.selected_target is None:
            return False

        if robot.position == self.selected_target:
            if self.auto_mission and self._advance_full_mission_target(robot):
                return True
            self.is_playing = False
            self.status_message = (
                "Mission Complete" if self.auto_mission else "Reached Target"
            )
            return False

        if robot.battery < DEFAULT_BATTERY_COST_PER_STEP:
            self.is_playing = False
            self.status_message = "Out of Battery"
            return False

        # Cập nhật vật cản động
        step_dynamic_obstacles(self.env, self.rng)

        if self.selected_algorithm == "Online-Replanning":
            prev_path = self.last_result.path if self.last_result and self.last_result.found else None
            res = online_replan_step(
                self.env, robot.robot_id, self.selected_target, current_path=prev_path
            )
            self.replan_total += int(res.metadata.get("replan_count", 0))
        else:
            if self.known_grid is None:
                self.known_grid = create_unknown_grid(self.env)
            res = partially_observable_step(
                self.env, robot.robot_id, self.selected_target, self.known_grid
            )

        self.last_result = res
        self.explored_step = len(res.visited_order)

        if not res.found or len(res.path) < 2:
            # Nếu vẫn có đường tĩnh thì chỉ bị vật cản động chắn tạm thời -> đứng chờ 1 nhịp
            if a_star(self.env, robot.position, self.selected_target).found:
                self.status_message = "Waiting (Blocked)"
                return True
            self.is_playing = False
            self.status_message = "No Path Found"
            return False

        next_pos = res.path[1]
        if not self.env.is_passable(next_pos, include_dynamic=True):
            self.status_message = "Waiting (Blocked)"
            return True

        self._move_robot_and_interact(robot, next_pos)
        if self.selected_algorithm == "Partially-Observable" and self.known_grid is not None:
            # Cập nhật cảm biến ngay tại vị trí mới để fog-of-war mở ra tức thì
            self.last_result = partially_observable_step(
                self.env, robot.robot_id, self.selected_target, self.known_grid
            )
            self.explored_step = len(self.last_result.visited_order)

        if robot.position == self.selected_target:
            if self.auto_mission and self._advance_full_mission_target(robot):
                return True
            self.is_playing = False
            self.status_message = (
                "Mission Complete" if self.auto_mission else "Reached Target"
            )
        elif not self.is_playing:
            self.status_message = f"Stepping ({self.selected_algorithm})"
        return True

    def _step_adversarial(self) -> bool:
        """Thực hiện 1 bước trong môi trường đối kháng (Alpha-Beta / Expectimax)."""
        robot = self.active_robot
        if self.env is None or robot is None or self.selected_target is None:
            return False

        if robot.position == self.selected_target:
            if self.auto_mission and self._advance_full_mission_target(robot):
                return True
            self.is_playing = False
            self.status_message = (
                "Mission Complete" if self.auto_mission else "Reached Target"
            )
            return False

        if robot.battery < DEFAULT_BATTERY_COST_PER_STEP:
            self.is_playing = False
            self.status_message = "Out of Battery"
            return False

        # Dùng waypoint cách tối đa 3 ô theo đường A* tĩnh để Alpha-Beta / Expectimax (depth=3)
        # vừa né được vật cản động vừa không bị kẹt sau dãy nhà dài
        local_goal = self.selected_target
        guide = a_star(self.env, robot.position, self.selected_target)
        if guide.found and len(guide.path) > 1:
            local_goal = guide.path[min(3, len(guide.path) - 1)]

        choose_fn = ADVERSARIAL_ALGOS[self.selected_algorithm]
        next_pos = choose_fn(self.env, robot.robot_id, local_goal, depth=3)

        if next_pos != robot.position and self.env.is_passable(next_pos, include_dynamic=True):
            self._move_robot_and_interact(robot, next_pos)

        step_dynamic_obstacles(self.env, self.rng)

        if robot.position == self.selected_target:
            if self.auto_mission and self._advance_full_mission_target(robot):
                return True
            self.is_playing = False
            self.status_message = (
                "Mission Complete" if self.auto_mission else "Reached Target"
            )
        elif not self.is_playing:
            self.status_message = f"Stepping ({self.selected_algorithm})"
        return True

    def _move_robot_and_interact(self, robot: Robot, next_pos: Position) -> None:
        """Di chuyển robot, trừ pin, cộng quãng đường và xử lý gom rác / đổ rác / sạc pin."""
        if self.env is None:
            return
        robot.position = next_pos
        robot.battery = max(0.0, robot.battery - DEFAULT_BATTERY_COST_PER_STEP)
        if robot.robot_id == self.active_robot_id:
            self.total_distance += self.env.step_cost(next_pos)
            self.traveled_path.append(next_pos)

        # Thu gom rác nếu đủ tải trọng (không vượt max_capacity)
        for trash in self.env.trash_nodes.values():
            if not trash.collected and trash.position == next_pos:
                if robot.current_load + trash.amount <= robot.max_capacity:
                    trash.collected = True
                    robot.current_load += trash.amount

        # Đổ rác tại điểm tập kết / sạc pin tại trạm sạc
        r, c = next_pos
        cell_code = self.env.grid[r][c]
        if cell_code == CELL_DUMP:
            robot.current_load = 0.0
        elif cell_code == CELL_CHARGE:
            robot.battery = robot.max_battery

    def reset_current_map(self) -> None:
        """Nạp lại bản đồ hiện tại về trạng thái ban đầu."""
        if self.map_paths:
            self.load_map(self.current_map_index)
        else:
            self.run_selected_algorithm()

    def next_map(self) -> None:
        """Chuyển sang bản đồ JSON tiếp theo trong thư mục maps/."""
        if not self.map_paths:
            return
        self.load_map(self.current_map_index + 1)

    @property
    def pedestrian_count(self) -> int:
        if self.env is None:
            return 0
        return sum(1 for o in self.env.dynamic_obstacles if o.kind != "vehicle")

    @property
    def vehicle_count(self) -> int:
        if self.env is None:
            return 0
        return sum(1 for o in self.env.dynamic_obstacles if o.kind == "vehicle")

    def set_dynamic_obstacle_counts(
        self, num_pedestrians: Optional[int] = None, num_vehicles: Optional[int] = None
    ) -> None:
        """Cập nhật trực tiếp số lượng người đi bộ và phương tiện trên bản đồ hiện tại."""
        if self.env is None:
            return

        target_ped = (
            max(0, min(20, num_pedestrians))
            if num_pedestrians is not None
            else self.pedestrian_count
        )
        target_veh = (
            max(0, min(20, num_vehicles))
            if num_vehicles is not None
            else self.vehicle_count
        )
        self.custom_pedestrians = target_ped
        self.custom_vehicles = target_veh

        peds = [o for o in self.env.dynamic_obstacles if o.kind != "vehicle"]
        vehs = [o for o in self.env.dynamic_obstacles if o.kind == "vehicle"]

        peds = peds[:target_ped]
        vehs = vehs[:target_veh]

        occupied = {r.position for r in self.env.robots.values()}
        occupied.update(t.position for t in self.env.trash_nodes.values() if not t.collected)
        occupied.update(o.position for o in peds)
        occupied.update(o.position for o in vehs)

        free_cells = [
            (r, c)
            for r in range(self.env.rows)
            for c in range(self.env.cols)
            if self.env.grid[r][c] == CELL_EMPTY and (r, c) not in occupied
        ]
        self.rng.shuffle(free_cells)

        def _spawn(kind: str, needed: int, target_list: List[DynamicObstacle]) -> None:
            while len(target_list) < needed and free_cells:
                pos = free_cells.pop()
                target_list.append(
                    DynamicObstacle(
                        obstacle_id=f"O{len(peds) + len(vehs) + 1}",
                        kind=kind,
                        position=pos,
                    )
                )

        _spawn("pedestrian", target_ped, peds)
        _spawn("vehicle", target_veh, vehs)

        combined = peds + vehs
        for idx, obs in enumerate(combined):
            obs.obstacle_id = f"O{idx + 1}"
        self.env.dynamic_obstacles = combined
        self.prev_obstacle_positions = {o.obstacle_id: o.position for o in combined}
        self.status_message = f"Ped:{len(peds)} Veh:{len(vehs)}"

    def generate_random_map(self) -> bool:
        """Sinh ngẫu nhiên 1 bản đồ khu dân cư mới cùng kích thước bản đồ hiện tại."""
        rows = self.env.rows if self.env is not None else 10
        cols = self.env.cols if self.env is not None else 10
        self._clear_run_state()
        self.error_message = None
        new_env = generate_random_environment(
            rows=rows,
            cols=cols,
            num_pedestrians=self.custom_pedestrians,
            num_vehicles=self.custom_vehicles,
        )
        self.custom_map_name = f"random_{rows}x{cols}"
        self._attach_environment(new_env)
        self.status_message = "Random Map"
        return True

    def change_speed(self, delta: int) -> None:
        """Tăng/giảm tốc độ chạy trong khoảng [2..30] bước/giây."""
        self.steps_per_second = max(
            MIN_STEPS_PER_SECOND,
            min(MAX_STEPS_PER_SECOND, self.steps_per_second + delta),
        )


def run_app() -> None:
    """Khởi chạy cửa sổ mô phỏng Pygame full màn hình (nhấn F11 để chuyển cửa sổ, ESC để thoát)."""
    import ctypes
    import pygame
    from ui.controls import (
        build_algorithm_buttons,
        build_obstacle_inputs,
        build_playback_buttons,
    )
    from ui.renderer import SimulationRenderer

    # Bật DPI-aware trên Windows để hiển thị sắc nét đúng độ phân giải gốc của màn hình
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

    pygame.init()
    windowed_size = (1140, 780)
    sidebar_w = 360
    is_fullscreen = True
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    cur_w, cur_h = screen.get_size()
    pygame.display.set_caption("Project T6 - Autonomous Waste Collection Robot AI Simulator")
    clock = pygame.time.Clock()

    session = SimulationSession(auto_mission=True, dynamic_env=True)
    renderer = SimulationRenderer(
        window_width=cur_w,
        window_height=cur_h,
        sidebar_width=sidebar_w,
    )

    def _toggle_fullscreen() -> None:
        nonlocal is_fullscreen, screen, algo_buttons, playback_buttons, all_buttons, obstacle_inputs
        is_fullscreen = not is_fullscreen
        if is_fullscreen:
            screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            screen = pygame.display.set_mode(windowed_size, pygame.RESIZABLE)
        cw, ch = screen.get_size()
        algo_buttons, playback_buttons, all_buttons, obstacle_inputs = _build_layout(cw, ch)

    def _build_layout(width: int, height: int):
        renderer.resize(width, height)
        pad_x = 18 if renderer.is_large_ui else 14
        sx = renderer.window_width - renderer.sidebar_width + pad_x
        sw = renderer.sidebar_width - 2 * pad_x
        ab = build_algorithm_buttons(
            x=sx,
            y=renderer.ALGO_BUTTONS_Y,
            width=sw,
            on_select_algorithm=session.select_algorithm,
            btn_height=renderer.algo_btn_h,
            group_stride=renderer.algo_group_stride,
            group_label_height=renderer.algo_group_label_h,
        )
        pb = build_playback_buttons(
            x=sx,
            y=renderer.PLAYBACK_BUTTONS_Y,
            width=sw,
            on_toggle_play=session.toggle_play,
            on_step=session.step_once,
            on_reset=session.reset_current_map,
            on_next_map=session.next_map,
            on_speed_down=lambda: session.change_speed(-2),
            on_speed_up=lambda: session.change_speed(2),
            on_random_map=session.generate_random_map,
            on_toggle_fullscreen=_toggle_fullscreen,
            btn_height=renderer.playback_btn_h,
            gap_y=renderer.playback_gap_y,
        )
        obs_inps = build_obstacle_inputs(
            x=sx,
            y=renderer.OBSTACLE_INPUTS_Y,
            width=sw,
            height=renderer.obstacle_input_h,
            pedestrians=session.pedestrian_count,
            vehicles=session.vehicle_count,
            on_pedestrians_change=lambda v: session.set_dynamic_obstacle_counts(num_pedestrians=v),
            on_vehicles_change=lambda v: session.set_dynamic_obstacle_counts(num_vehicles=v),
        )
        return ab, pb, ab + pb, obs_inps

    algo_buttons, playback_buttons, all_buttons, obstacle_inputs = _build_layout(cur_w, cur_h)

    key_to_algo = {
        pygame.K_1: "BFS",
        pygame.K_2: "DFS",
        pygame.K_3: "Greedy",
        pygame.K_4: "A*",
        pygame.K_5: "Hill-Climbing",
        pygame.K_6: "Simulated Annealing",
        pygame.K_7: "CSP-Backtracking",
        pygame.K_8: "CSP-ForwardChecking",
        pygame.K_9: "Online-Replanning",
        pygame.K_0: "Partially-Observable",
        pygame.K_a: "Alpha-Beta",
        pygame.K_e: "Expectimax",
    }

    step_accumulator = 0.0
    anim_time = 0.0
    anim_progress = 1.0
    last_move_tick = session.move_tick
    running = True

    while running:
        # Giới hạn dt tối đa 50ms để tránh giật nhảy cóc khi thuật toán vừa tính toán xong
        dt = min(clock.tick(60) / 1000.0, 0.05)
        anim_time += dt

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                continue

            if event.type == pygame.VIDEORESIZE and not is_fullscreen:
                new_w = max(960, event.w)
                new_h = max(760, event.h)
                screen = pygame.display.set_mode((new_w, new_h), pygame.RESIZABLE)
                algo_buttons, playback_buttons, all_buttons, obstacle_inputs = _build_layout(new_w, new_h)
                continue

            # Ưu tiên ô nhập số lượng người/xe khi đang click hoặc gõ phím
            input_handled = False
            for inp in obstacle_inputs:
                if inp.handle_event(event):
                    input_handled = True
            if input_handled:
                continue

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_F11:
                    _toggle_fullscreen()
                elif event.key == pygame.K_g:
                    session.generate_random_map()
                elif event.key in key_to_algo:
                    session.select_algorithm(key_to_algo[event.key])
                elif event.key == pygame.K_SPACE:
                    session.toggle_play()
                elif event.key == pygame.K_RIGHT:
                    session.is_playing = False
                    session.step_once()
                elif event.key == pygame.K_r:
                    session.reset_current_map()
                elif event.key == pygame.K_m:
                    session.next_map()
                elif event.key == pygame.K_f:
                    session.toggle_auto_mission()
                elif event.key == pygame.K_d:
                    session.dynamic_env = not session.dynamic_env
                    session.status_message = (
                        "Dynamic Env ON" if session.dynamic_env else "Dynamic Env OFF"
                    )
                elif event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                    session.change_speed(2)
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    session.change_speed(-2)
                continue

            button_clicked = False
            for btn in all_buttons:
                if btn.handle_event(event):
                    button_clicked = True

            if (
                not button_clicked
                and event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
                and event.pos[0] < renderer.map_viewport_width
            ):
                grid_pos = renderer.pixel_to_grid(event.pos[0], event.pos[1], session.env)
                if grid_pos is not None:
                    session.select_target(grid_pos)

        step_interval = 1.0 / max(1, session.steps_per_second)
        if session.is_playing:
            step_accumulator += dt
            # Tối đa 1 bước mỗi frame để mọi ô di chuyển đều được trượt mượt, không nhảy cóc
            if step_accumulator >= step_interval:
                step_accumulator -= step_interval
                if step_accumulator >= step_interval:
                    step_accumulator = 0.0
                session.step_once()
        else:
            step_accumulator = 0.0

        # Nếu vừa có bước di chuyển mới (kể cả bước cuối cùng khi vừa chạm đích hoặc nhấn Step ->)
        # thì chạy animation trượt mượt trọn vẹn từ 0.0 -> 1.0 thay vì giật tới đích ngay lập tức
        if session.move_tick != last_move_tick:
            last_move_tick = session.move_tick
            anim_progress = (
                min(0.25, step_accumulator / step_interval) if session.is_playing else 0.0
            )

        if session.is_playing:
            anim_progress = min(1.0, step_accumulator / step_interval)
        elif anim_progress < 1.0:
            anim_progress = min(1.0, anim_progress + dt / step_interval)

        interp = anim_progress

        # Đồng bộ trạng thái active cho các nút thuật toán và nút Start/Pause
        for btn in algo_buttons:
            btn.active = btn.tag == session.selected_algorithm
        if playback_buttons:
            playback_buttons[0].active = session.is_playing
            playback_buttons[0].label = "Pause" if session.is_playing else "Start"

        # Đồng bộ số lượng người/xe thực tế lên 2 ô nhập liệu
        if len(obstacle_inputs) >= 2:
            obstacle_inputs[0].set_value(session.pedestrian_count)
            obstacle_inputs[1].set_value(session.vehicle_count)

        renderer.render(
            screen,
            session.env,
            session=session,
            buttons=all_buttons,
            anim_time=anim_time,
            mouse_pos=pygame.mouse.get_pos(),
            interp=interp,
            inputs=obstacle_inputs,
        )
        pygame.display.flip()

    pygame.quit()
