"""Môi trường bản đồ lưới khu dân cư (GridMap & Environment) - [Thành viên A]."""

import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union

from core.config import (
    CELL_CHARGE,
    CELL_DUMP,
    CELL_RESTRICTED,
    CELL_WALL,
    DEFAULT_STEP_COST,
    DIRECTIONS_4,
    RESTRICTED_STEP_COST,
)
from core.models import DynamicObstacle, Position, Robot, TrashNode


class ResidentialEnvironment:
    """Quản lý bản đồ khu dân cư, robot, rác, trạm tập kết, trạm sạc và vật cản."""

    def __init__(
        self,
        grid: List[List[int]],
        robots: List[Robot],
        trash_nodes: List[TrashNode],
        dynamic_obstacles: Optional[List[DynamicObstacle]] = None,
    ) -> None:
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if self.rows > 0 else 0
        self.robots: Dict[str, Robot] = {r.robot_id: r for r in robots}
        self.trash_nodes: Dict[str, TrashNode] = {t.trash_id: t for t in trash_nodes}
        self.dynamic_obstacles: List[DynamicObstacle] = dynamic_obstacles or []

    def in_bounds(self, pos: Position) -> bool:
        r, c = pos
        return 0 <= r < self.rows and 0 <= c < self.cols

    def is_passable(self, pos: Position, include_dynamic: bool = True) -> bool:
        if not self.in_bounds(pos):
            return False
        r, c = pos
        if self.grid[r][c] == CELL_WALL:
            return False
        if include_dynamic and any(obs.position == pos for obs in self.dynamic_obstacles):
            return False
        return True

    def step_cost(self, pos: Position) -> float:
        r, c = pos
        if self.grid[r][c] == CELL_RESTRICTED:
            return RESTRICTED_STEP_COST
        return DEFAULT_STEP_COST

    def get_neighbors(self, pos: Position, include_dynamic: bool = True) -> List[Position]:
        r, c = pos
        neighbors: List[Position] = []
        for dr, dc in DIRECTIONS_4:
            nxt = (r + dr, c + dc)
            if self.is_passable(nxt, include_dynamic=include_dynamic):
                neighbors.append(nxt)
        return neighbors

    def find_cells(self, cell_type: int) -> List[Position]:
        return [
            (r, c)
            for r in range(self.rows)
            for c in range(self.cols)
            if self.grid[r][c] == cell_type
        ]

    @property
    def dump_stations(self) -> List[Position]:
        return self.find_cells(CELL_DUMP)

    @property
    def charge_stations(self) -> List[Position]:
        return self.find_cells(CELL_CHARGE)

    @classmethod
    def from_json(cls, path: Union[str, Path]) -> "ResidentialEnvironment":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        robots = [
            Robot(
                robot_id=item["id"],
                position=tuple(item["pos"]),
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
                position=tuple(item["pos"]),
                amount=item.get("amount", 1.0),
                priority=item.get("priority", 1),
            )
            for item in data.get("trash", [])
        ]
        obstacles = [
            DynamicObstacle(
                obstacle_id=item["id"],
                kind=item.get("kind", "pedestrian"),
                position=tuple(item["pos"]),
            )
            for item in data.get("dynamic_obstacles", [])
        ]
        return cls(
            grid=data["grid"],
            robots=robots,
            trash_nodes=trash_nodes,
            dynamic_obstacles=obstacles,
        )
