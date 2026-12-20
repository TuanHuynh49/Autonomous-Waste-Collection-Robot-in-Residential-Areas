"""Môi trường bản đồ lưới khu dân cư (GridMap & Environment) - [Thành viên A]."""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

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
