"""Môi trường bản đồ lưới khu dân cư (GridMap & Environment) - [Thành viên A]."""

from collections import deque
import json
import random
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple, Union

from core.config import (
    CELL_CHARGE,
    CELL_DUMP,
    CELL_EMPTY,
    CELL_RESTRICTED,
    CELL_WALL,
    DEFAULT_STEP_COST,
    DIRECTIONS_4,
    RESTRICTED_STEP_COST,
)
from core.models import DynamicObstacle, Position, Robot, TrashNode

VALID_CELL_CODES = {
    CELL_EMPTY,
    CELL_WALL,
    CELL_RESTRICTED,
    CELL_DUMP,
    CELL_CHARGE,
}


def _validate_grid(grid: Any) -> Tuple[int, int]:
    """Kiểm tra lưới bản đồ không rỗng, hình chữ nhật và chỉ chứa mã ô {0..4}."""
    if not isinstance(grid, list) or len(grid) == 0:
        raise ValueError("Grid must be a non-empty 2D list.")

    first_row = grid[0]
    if not isinstance(first_row, list) or len(first_row) == 0:
        raise ValueError("Grid rows must be non-empty lists.")

    cols = len(first_row)
    for r, row in enumerate(grid):
        if not isinstance(row, list) or len(row) != cols:
            raise ValueError(
                f"Grid must be rectangular: row {r} has length {len(row) if isinstance(row, list) else 'invalid'}, expected {cols}."
            )
        for c, cell in enumerate(row):
            if isinstance(cell, bool) or not isinstance(cell, int) or cell not in VALID_CELL_CODES:
                raise ValueError(
                    f"Invalid cell code {cell!r} at ({r}, {c}); expected one of {sorted(VALID_CELL_CODES)}."
                )

    return len(grid), cols


def _parse_and_validate_position(
    grid: List[List[int]], rows: int, cols: int, raw_pos: Any, label: str
) -> Position:
    """Chuyển đổi [row, col] thành tuple (row, col) và kiểm tra nằm trong biên, không đè lên tường."""
    if not isinstance(raw_pos, (list, tuple)) or len(raw_pos) != 2:
        raise ValueError(f"{label} position must be a 2-element [row, col] sequence.")

    r, c = raw_pos
    if isinstance(r, bool) or isinstance(c, bool) or not isinstance(r, int) or not isinstance(c, int):
        raise ValueError(f"{label} position ({r!r}, {c!r}) must contain integer coordinates.")

    if not (0 <= r < rows and 0 <= c < cols):
        raise ValueError(f"{label} position ({r}, {c}) is out of bounds for {rows}x{cols} grid.")

    if grid[r][c] == CELL_WALL:
        raise ValueError(f"{label} position ({r}, {c}) cannot be placed on a wall.")

    return (r, c)


class ResidentialEnvironment:
    """Quản lý bản đồ khu dân cư, robot, rác, trạm tập kết, trạm sạc và vật cản."""

    def __init__(
        self,
        grid: List[List[int]],
        robots: List[Robot],
        trash_nodes: List[TrashNode],
        dynamic_obstacles: Optional[List[DynamicObstacle]] = None,
    ) -> None:
        rows, cols = _validate_grid(grid)
        self.grid = grid
        self.rows = rows
        self.cols = cols
        self.robots: Dict[str, Robot] = {r.robot_id: r for r in robots}
        self.trash_nodes: Dict[str, TrashNode] = {t.trash_id: t for t in trash_nodes}
        self.dynamic_obstacles: List[DynamicObstacle] = dynamic_obstacles or []

    def in_bounds(self, pos: Position) -> bool:
        """Kiểm tra tọa độ (row, col) có nằm trong phạm vi bản đồ không."""
        r, c = pos
        return 0 <= r < self.rows and 0 <= c < self.cols

    def is_passable(self, pos: Position, include_dynamic: bool = True) -> bool:
        """Kiểm tra ô (row, col) có đi qua được không (không ngoài biên, không là tường, và không trùng vật cản động nếu bật)."""
        if not self.in_bounds(pos):
            return False
        r, c = pos
        if self.grid[r][c] == CELL_WALL:
            return False
        if include_dynamic and any(obs.position == pos for obs in self.dynamic_obstacles):
            return False
        return True

    def step_cost(self, pos: Position) -> float:
        """Trả về chi phí khi đi vào ô pos: 5.0 cho khu nguy hiểm, 1.0 cho ô thường."""
        r, c = pos
        if self.grid[r][c] == CELL_RESTRICTED:
            return RESTRICTED_STEP_COST
        return DEFAULT_STEP_COST

    def get_neighbors(self, pos: Position, include_dynamic: bool = True) -> List[Position]:
        """Trả về danh sách các ô kề hợp lệ theo 4 hướng chuẩn DIRECTIONS_4."""
        r, c = pos
        neighbors: List[Position] = []
        for dr, dc in DIRECTIONS_4:
            nxt = (r + dr, c + dc)
            if self.is_passable(nxt, include_dynamic=include_dynamic):
                neighbors.append(nxt)
        return neighbors

    def find_cells(self, cell_type: int) -> List[Position]:
        """Tìm tất cả tọa độ (row, col) có mã ô bằng cell_type."""
        return [
            (r, c)
            for r in range(self.rows)
            for c in range(self.cols)
            if self.grid[r][c] == cell_type
        ]

    @property
    def dump_stations(self) -> List[Position]:
        """Danh sách tọa độ các điểm tập kết rác (CELL_DUMP)."""
        return self.find_cells(CELL_DUMP)

    @property
    def charge_stations(self) -> List[Position]:
        """Danh sách tọa độ các trạm sạc pin (CELL_CHARGE)."""
        return self.find_cells(CELL_CHARGE)

    @classmethod
    def from_json(cls, path: Union[str, Path]) -> "ResidentialEnvironment":
        """Đọc và kiểm tra hợp lệ bản đồ khu dân cư từ file JSON."""
        file_path = Path(path)
        if not file_path.exists():
            raise FileNotFoundError(f"Map file not found: {file_path}")

        try:
            data = json.loads(file_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Malformed JSON in map file {file_path}: {exc}") from exc

        if not isinstance(data, dict) or "grid" not in data:
            raise ValueError(f"Map file {file_path} must be a JSON object containing a 'grid' field.")

        grid = data["grid"]
        rows, cols = _validate_grid(grid)

        robots = [
            Robot(
                robot_id=item["id"],
                position=_parse_and_validate_position(
                    grid, rows, cols, item["pos"], f"Robot '{item['id']}'"
                ),
                max_battery=item.get("max_battery", 100.0),
                battery=item.get("battery", item.get("max_battery", 100.0)),
                max_capacity=item.get("max_capacity", 10.0),
                sensor_radius=item.get("sensor_radius", 3),
            )
            for item in data.get("robots", [])
        ]
        trash_nodes = [
            TrashNode(
                trash_id=item["id"],
                position=_parse_and_validate_position(
                    grid, rows, cols, item["pos"], f"Trash '{item['id']}'"
                ),
                amount=item.get("amount", 1.0),
                priority=item.get("priority", 1),
            )
            for item in data.get("trash", [])
        ]
        obstacles = [
            DynamicObstacle(
                obstacle_id=item["id"],
                kind=item.get("kind", "pedestrian"),
                position=_parse_and_validate_position(
                    grid, rows, cols, item["pos"], f"Obstacle '{item['id']}'"
                ),
            )
            for item in data.get("dynamic_obstacles", [])
        ]
        return cls(
            grid=grid,
            robots=robots,
            trash_nodes=trash_nodes,
            dynamic_obstacles=obstacles,
        )


def generate_random_environment(
    rows: int = 10,
    cols: int = 10,
    seed: Optional[int] = None,
    num_pedestrians: Optional[int] = None,
    num_vehicles: Optional[int] = None,
) -> ResidentialEnvironment:
    """
    Sinh ngẫu nhiên 1 bản đồ khu dân cư hợp lệ (đảm bảo liên thông 100% bằng BFS):
    - Đường vòng ngoài + các cụm nhà dân (CELL_WALL) xen kẽ đường phố.
    - Trạm sạc (CELL_CHARGE) ở 2 góc đối diện, điểm tập kết (CELL_DUMP) ở 2 góc còn lại.
    - Vùng nguy hiểm (CELL_RESTRICTED), điểm rác, robot và vật cản động tỷ lệ theo kích thước bản đồ.
    """
    rng = random.Random(seed)
    rows = max(8, rows)
    cols = max(8, cols)

    grid: List[List[int]] = [[CELL_EMPTY for _ in range(cols)] for _ in range(rows)]

    # 1. Đặt trạm sạc & điểm tập kết ở 4 góc bản đồ
    grid[0][0] = CELL_CHARGE
    grid[rows - 1][cols - 1] = CELL_CHARGE
    grid[0][cols - 1] = CELL_DUMP
    grid[rows - 1][0] = CELL_DUMP

    # 2. Sinh các cụm nhà dân (1x2, 2x1, 2x2) bên trong lõi bản đồ (chừa vành đai ngoài làm đường)
    target_walls = int(rows * cols * 0.24)
    placed_walls = 0
    attempts = 0
    while placed_walls < target_walls and attempts < rows * cols * 4:
        attempts += 1
        br = rng.randint(1, rows - 2)
        bc = rng.randint(1, cols - 2)
        bh = rng.choice([1, 2])
        bw = rng.choice([1, 2])
        cells: List[Position] = []
        for r in range(br, min(rows - 1, br + bh)):
            for c in range(bc, min(cols - 1, bc + bw)):
                if grid[r][c] == CELL_EMPTY:
                    cells.append((r, c))
        if not cells:
            continue
        for r, c in cells:
            grid[r][c] = CELL_WALL
        placed_walls += len(cells)

    # 3. Kiểm tra liên thông bằng BFS từ (0, 0); các ô đường bị cô lập sẽ biến thành tường
    reachable: Set[Position] = set()
    q: deque = deque([(0, 0)])
    reachable.add((0, 0))
    while q:
        r, c = q.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if (nr, nc) not in reachable and grid[nr][nc] != CELL_WALL:
                    reachable.add((nr, nc))
                    q.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == CELL_EMPTY and (r, c) not in reachable:
                grid[r][c] = CELL_WALL

    # Đảm bảo 4 góc trạm luôn thông thoáng
    for sr, sc in ((0, 0), (rows - 1, cols - 1), (0, cols - 1), (rows - 1, 0)):
        if (sr, sc) not in reachable:
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = sr + dr, sc + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == CELL_WALL:
                    grid[nr][nc] = CELL_EMPTY
                    reachable.add((nr, nc))

    # 4. Rải 1 ít vùng nguy hiểm (CELL_RESTRICTED) trên các ô đường bên trong
    road_cells = [
        (r, c)
        for (r, c) in reachable
        if grid[r][c] == CELL_EMPTY
    ]
    rng.shuffle(road_cells)

    num_hazards = max(2, int(len(road_cells) * 0.08))
    hazard_candidates = [p for p in road_cells if 1 <= p[0] <= rows - 2 and 1 <= p[1] <= cols - 2]
    for pos in hazard_candidates[:num_hazards]:
        grid[pos[0]][pos[1]] = CELL_RESTRICTED

    # 5. Quy mô robot / điểm rác / vật cản động theo kích thước bản đồ
    if rows <= 12:
        num_robots, max_bat, max_cap, sensor_r = 2, 100.0, 6.0, 3
        num_trash, num_obs = 5, 2
    elif rows <= 22:
        num_robots, max_bat, max_cap, sensor_r = 3, 150.0, 8.0, 3
        num_trash, num_obs = 8, 4
    else:
        num_robots, max_bat, max_cap, sensor_r = 4, 220.0, 10.0, 4
        num_trash, num_obs = 12, 6

    used: Set[Position] = {(0, 0), (rows - 1, cols - 1), (0, cols - 1), (rows - 1, 0)}

    # Đặt robot gần các góc bản đồ trên ô đường trống
    preferred_starts = [
        (0, 1),
        (rows - 1, cols - 2),
        (rows // 2, cols // 2),
        (1, cols - 1),
    ]
    robots: List[Robot] = []
    for i in range(num_robots):
        pos = preferred_starts[i] if i < len(preferred_starts) else None
        if pos is None or pos not in reachable or pos in used or grid[pos[0]][pos[1]] != CELL_EMPTY:
            pos = next(
                (p for p in road_cells if p not in used and grid[p[0]][p[1]] == CELL_EMPTY),
                (0, 0),
            )
        used.add(pos)
        robots.append(
            Robot(
                robot_id=f"R{i + 1}",
                position=pos,
                battery=max_bat,
                max_battery=max_bat,
                max_capacity=max_cap,
                sensor_radius=sensor_r,
            )
        )

    # Đặt điểm rác (đảm bảo tổng khối lượng rác <= tổng tải trọng các robot để CSP khả thi)
    trash_pool = [p for p in road_cells if p not in used and grid[p[0]][p[1]] == CELL_EMPTY]
    rng.shuffle(trash_pool)
    trash_nodes: List[TrashNode] = []
    total_cap = num_robots * max_cap
    used_trash_weight = 0.0
    for i, pos in enumerate(trash_pool[:num_trash]):
        remaining_slots = max(1, num_trash - i)
        max_allowed = max(1.0, (total_cap - used_trash_weight) / remaining_slots)
        amt = round(min(max_allowed, rng.choice([1.5, 2.0, 2.5])), 1)
        used_trash_weight += amt
        used.add(pos)
        trash_nodes.append(
            TrashNode(
                trash_id=f"T{i + 1}",
                position=pos,
                amount=amt,
                priority=rng.choice([1, 1, 2]),
            )
        )

    # Đặt vật cản động (người đi bộ & phương tiện) theo số lượng tùy chọn hoặc mặc định
    n_ped = max(0, num_pedestrians) if num_pedestrians is not None else (num_obs + 1) // 2
    n_veh = max(0, num_vehicles) if num_vehicles is not None else num_obs // 2
    obs_pool = [p for p in road_cells if p not in used and grid[p[0]][p[1]] == CELL_EMPTY]
    rng.shuffle(obs_pool)
    obstacles: List[DynamicObstacle] = []
    idx_obs = 0
    for _ in range(n_ped):
        if idx_obs >= len(obs_pool):
            break
        pos = obs_pool[idx_obs]
        idx_obs += 1
        used.add(pos)
        obstacles.append(
            DynamicObstacle(
                obstacle_id=f"O{len(obstacles) + 1}",
                kind="pedestrian",
                position=pos,
            )
        )
    for _ in range(n_veh):
        if idx_obs >= len(obs_pool):
            break
        pos = obs_pool[idx_obs]
        idx_obs += 1
        used.add(pos)
        obstacles.append(
            DynamicObstacle(
                obstacle_id=f"O{len(obstacles) + 1}",
                kind="vehicle",
                position=pos,
            )
        )

    return ResidentialEnvironment(
        grid=grid,
        robots=robots,
        trash_nodes=trash_nodes,
        dynamic_obstacles=obstacles,
    )
