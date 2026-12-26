"""
Mô phỏng vật cản động trong khu dân cư (người đi bộ, phương tiện, đường bị chặn tạm thời)
Người phụ trách: [Thành viên A - Tuấn]
Lịch trình: Ngày 6
"""

import random
from typing import List, Optional

from core.config import CELL_EMPTY, CELL_WALL, DIRECTIONS_4
from core.environment import ResidentialEnvironment
from core.models import Position


def step_dynamic_obstacles(
    env: ResidentialEnvironment, rng: Optional[random.Random] = None
) -> List[Position]:
    """
    Cập nhật vị trí tất cả vật cản động thêm 1 bước thời gian.

    - Người đi bộ ("pedestrian"): chọn ngẫu nhiên 1 ô kề đi được (hoặc đứng yên).
    - Phương tiện ("vehicle"): tiếp tục di chuyển theo hướng velocity hiện tại;
      nếu bị tường/robot/vật cản khác chặn thì đổi hướng sang 1 hướng hợp lệ khác.
    - Đảm bảo không đi xuyên tường, không ra ngoài biên và không đè lên robot.
    """
    generator = rng if rng is not None else random.Random()
    robot_positions = {r.position for r in env.robots.values()}
    occupied = {obs.position for obs in env.dynamic_obstacles}
    updated_positions: List[Position] = []

    for obs in env.dynamic_obstacles:
        old_pos = obs.position
        occupied.discard(old_pos)

        candidates = [
            nxt
            for nxt in env.get_neighbors(old_pos, include_dynamic=False)
            if nxt not in robot_positions and nxt not in occupied
        ]

        new_pos = old_pos
        if obs.kind == "vehicle" and candidates:
            dr, dc = obs.velocity
            preferred = (old_pos[0] + dr, old_pos[1] + dc)
            if (dr, dc) != (0, 0) and preferred in candidates:
                new_pos = preferred
            else:
                new_pos = generator.choice(candidates)
                obs.velocity = (new_pos[0] - old_pos[0], new_pos[1] - old_pos[1])
        elif candidates:
            # Người đi bộ có thể đi sang 1 ô kề hoặc đứng yên
            new_pos = generator.choice(candidates + [old_pos])
            obs.velocity = (new_pos[0] - old_pos[0], new_pos[1] - old_pos[1])

        obs.position = new_pos
        occupied.add(new_pos)
        updated_positions.append(new_pos)

    return updated_positions


def block_cell_temporarily(env: ResidentialEnvironment, pos: Position) -> Optional[int]:
    """Chặn tạm thời 1 ô đường đi (biến thành CELL_WALL) và trả về mã ô gốc để khôi phục sau."""
    if not env.in_bounds(pos):
        return None
    r, c = pos
    original = env.grid[r][c]
    env.grid[r][c] = CELL_WALL
    return original


def unblock_cell(
    env: ResidentialEnvironment, pos: Position, original_code: int = CELL_EMPTY
) -> bool:
    """Khôi phục ô bị chặn tạm thời về mã ô ban đầu."""
    if not env.in_bounds(pos):
        return False
    r, c = pos
    env.grid[r][c] = original_code
    return True
