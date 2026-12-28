"""
Nhóm 6 – Adversarial Search: Expectimax
Người phụ trách: [Thành viên B - Duy]

Chọn bước đi an toàn bằng Expectimax:
- Nút MAX (Robot): chọn bước có giá trị kỳ vọng cao nhất.
- Nút CHANCE (Vật cản động): di chuyển ngẫu nhiên theo xác suất đều (tính trung bình cộng).
"""

from algorithms.adversarial.alpha_beta import _nearest_obstacle, evaluate_state
from core.environment import ResidentialEnvironment
from core.interfaces import Position


def choose_move_expectimax(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """
    [Thành viên B - Duy] Expectimax (MAX = Robot, CHANCE = Vật cản động di chuyển ngẫu nhiên).

    - Công thức:
        MAX(s)    = max giá trị CHANCE của các nước đi hợp lệ của robot.
        CHANCE(s) = trung bình cộng (1 / k) * tổng MAX trên k nước đi có thể của vật cản.
    - Độ phức tạp: Thời gian O(b^d), Không gian O(d) với b <= 5, d = depth.
    """
    if robot_id not in env.robots:
        raise KeyError(f"Unknown robot_id: {robot_id}")

    robot_pos = env.robots[robot_id].position
    if robot_pos == goal:
        return robot_pos

    obs_pos = _nearest_obstacle(env, robot_pos)

    def get_robot_moves(r_pos, o_pos):
        """Các ô kề đi được (không đâm tường/vật cản) + đứng yên."""
        moves = [p for p in env.get_neighbors(r_pos, include_dynamic=False) if p != o_pos]
        moves.append(r_pos)
        return moves

    def get_obstacle_moves(o_pos):
        """Các ô vật cản có thể đi tới (hoặc đứng yên) với xác suất đều."""
        if o_pos is None:
            return [None]
        moves = env.get_neighbors(o_pos, include_dynamic=False)
        moves.append(o_pos)
        return moves

    def max_value(r_pos, o_pos, d):
        # Dừng khi hết độ sâu, tới đích hoặc va chạm
        if d == 0 or r_pos == goal or (o_pos is not None and r_pos == o_pos):
            return evaluate_state(env, r_pos, goal, o_pos), r_pos

        best_score = float("-inf")
        best_move = r_pos
        for move in get_robot_moves(r_pos, o_pos):
            score = chance_value(move, o_pos, d - 1)
            if score > best_score:
                best_score = score
                best_move = move
        return best_score, best_move

    def chance_value(r_pos, o_pos, d):
        if d == 0 or r_pos == goal or (o_pos is not None and r_pos == o_pos):
            return evaluate_state(env, r_pos, goal, o_pos)

        obs_moves = get_obstacle_moves(o_pos)
        total = 0.0
        for o_move in obs_moves:
            score, _ = max_value(r_pos, o_move, d - 1)
            total += score
        return total / len(obs_moves)

    _, chosen_move = max_value(robot_pos, obs_pos, max(1, depth))
    return chosen_move
