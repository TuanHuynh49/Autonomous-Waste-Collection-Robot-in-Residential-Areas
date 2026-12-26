"""
Quản lý logic vận hành pin & dung tích rác của Robot
Người phụ trách: [Thành viên A - Tuấn]
Lịch trình: Ngày 5
"""

from typing import Dict, List, Optional

from core.config import (
    CELL_CHARGE,
    CELL_DUMP,
    DEFAULT_BATTERY_COST_PER_STEP,
)
from core.environment import ResidentialEnvironment
from core.models import Position, Robot


def needs_dump(robot: Robot, next_trash_amount: float = 0.0) -> bool:
    """Kiểm tra robot có cần về điểm tập kết đổ rác không (đầy hoặc không đủ chỗ cho điểm rác kế tiếp)."""
    return robot.is_full or (robot.current_load + next_trash_amount > robot.max_capacity)


def needs_charge(robot: Robot, estimated_steps: float = 0.0) -> bool:
    """Kiểm tra robot có cần về trạm sạc không (pin yếu <= 20% hoặc không đủ pin cho hành trình ước lượng)."""
    required_energy = estimated_steps * DEFAULT_BATTERY_COST_PER_STEP
    return robot.is_low_battery or (robot.battery < required_energy)


def nearest_station(
    pos: Position, stations: List[Position]
) -> Optional[Position]:
    """Chọn trạm (tập kết rác hoặc sạc pin) gần vị trí hiện tại nhất theo khoảng cách Manhattan."""
    if not stations:
        return None
    return min(stations, key=lambda s: abs(pos[0] - s[0]) + abs(pos[1] - s[1]))


def step_robot(
    env: ResidentialEnvironment, robot_id: str, next_pos: Position
) -> Dict[str, object]:
    """
    Di chuyển robot 1 bước hợp lệ sang next_pos và cập nhật trạng thái pin, thu gom rác, đổ rác, sạc pin.

    Trả về dict sự kiện xảy ra ở bước này:
    - moved (bool), collected_trash_id (Optional[str]), dumped (bool), charged (bool), reason (str).
    """
    if robot_id not in env.robots:
        raise KeyError(f"Unknown robot_id: {robot_id}")

    robot = env.robots[robot_id]
    events: Dict[str, object] = {
        "moved": False,
        "collected_trash_id": None,
        "dumped": False,
        "charged": False,
        "reason": "ok",
    }

    if next_pos != robot.position:
        manhattan = abs(next_pos[0] - robot.position[0]) + abs(
            next_pos[1] - robot.position[1]
        )
        if manhattan != 1:
            events["reason"] = "invalid_step_distance"
            return events
        if not env.is_passable(next_pos, include_dynamic=True):
            events["reason"] = "blocked"
            return events
        if robot.battery < DEFAULT_BATTERY_COST_PER_STEP:
            events["reason"] = "out_of_battery"
            return events

        robot.position = next_pos
        robot.battery = max(0.0, robot.battery - DEFAULT_BATTERY_COST_PER_STEP)
        events["moved"] = True

    # 1. Kiểm tra thu gom rác tại vị trí mới
    for trash in env.trash_nodes.values():
        if not trash.collected and trash.position == robot.position:
            if robot.current_load + trash.amount <= robot.max_capacity:
                trash.collected = True
                robot.current_load += trash.amount
                events["collected_trash_id"] = trash.trash_id
            break

    # 2. Kiểm tra đổ rác tại điểm tập kết
    r, c = robot.position
    if env.grid[r][c] == CELL_DUMP and robot.current_load > 0.0:
        robot.current_load = 0.0
        events["dumped"] = True

    # 3. Kiểm tra sạc pin tại trạm sạc
    if env.grid[r][c] == CELL_CHARGE and robot.battery < robot.max_battery:
        robot.battery = robot.max_battery
        events["charged"] = True

    return events
