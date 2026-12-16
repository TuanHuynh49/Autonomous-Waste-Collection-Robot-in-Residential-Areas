"""Các thực thể dữ liệu chính trong mô phỏng khu dân cư."""

from dataclasses import dataclass, field
from typing import List, Tuple

Position = Tuple[int, int]


@dataclass
class TrashNode:
    trash_id: str
    position: Position
    amount: float = 1.0
    priority: int = 1
    collected: bool = False


@dataclass
class DynamicObstacle:
    obstacle_id: str
    kind: str  # "pedestrian" | "vehicle"
    position: Position
    velocity: Position = (0, 0)


@dataclass
class Robot:
    robot_id: str
    position: Position
    max_battery: float = 100.0
    battery: float = 100.0
    max_capacity: float = 10.0
    current_load: float = 0.0
    sensor_radius: int = 3
    assigned_trash_ids: List[str] = field(default_factory=list)

    @property
    def is_full(self) -> bool:
        return self.current_load >= self.max_capacity

    @property
    def is_low_battery(self) -> bool:
        return self.battery <= 0.2 * self.max_battery
