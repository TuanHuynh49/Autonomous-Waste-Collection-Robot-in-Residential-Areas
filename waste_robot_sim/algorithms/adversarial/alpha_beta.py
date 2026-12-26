"""
Nhóm 6 – Adversarial Search: Minimax + Alpha-Beta Pruning
Người phụ trách: [Thành viên A - Tuấn]

Bám sát mã giả chuẩn trong Russell & Norvig (2020),
Artificial Intelligence: A Modern Approach (4th ed.), Figure 5.7:

    function ALPHA-BETA-SEARCH(game, state) returns an action
        value, move <- MAX-VALUE(game, state, -inf, +inf)
        return move

    function MAX-VALUE(game, state, alpha, beta) returns a (utility, move) pair
        if cutoff(state) then return EVAL(state), null
        v <- -inf
        for each a in ACTIONS(state) do
            v2, a2 <- MIN-VALUE(game, RESULT(state, a), alpha, beta)
            if v2 > v then
                v, move <- v2, a
                alpha <- max(alpha, v)
            if v >= beta then return v, move
        return v, move

    function MIN-VALUE(game, state, alpha, beta) returns a (utility, move) pair
        if cutoff(state) then return EVAL(state), null
        v <- +inf
        for each a in ACTIONS(state) do
            v2, a2 <- MAX-VALUE(game, RESULT(state, a), alpha, beta)
            if v2 < v then
                v, move <- v2, a
                beta <- min(beta, v)
            if v <= alpha then return v, move
        return v, move
"""

from core.config import CELL_RESTRICTED
from core.environment import ResidentialEnvironment
from core.interfaces import Position


def _manhattan(a, b):
    """Tính khoảng cách Manhattan giữa 2 ô."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def _nearest_obstacle(env, robot_pos):
    """Tìm vị trí vật cản động gần robot nhất (trả về None nếu không có vật cản động)."""
    if not env.dynamic_obstacles:
        return None
    best_obs = env.dynamic_obstacles[0].position
    best_dist = _manhattan(robot_pos, best_obs)
    for obs in env.dynamic_obstacles[1:]:
        d = _manhattan(robot_pos, obs.position)
        if d < best_dist:
            best_dist = d
            best_obs = obs.position
    return best_obs


def evaluate_state(env, robot_pos, goal, obs_pos):
    """
    Hàm đánh giá trạng thái EVAL(state) (điểm càng cao càng có lợi cho robot):
    - Đạt tới đích (goal): thưởng lớn (+1000).
    - Va chạm vật cản (robot_pos == obs_pos): phạt cực nặng (-1000).
    - Càng gần đích điểm càng cao (-10 * khoảng cách tới goal).
    - Giữ khoảng cách an toàn với vật cản động (nếu khoảng cách <= 2 thì phạt thêm).
    - Nếu đứng trong khu nguy hiểm (CELL_RESTRICTED) thì trừ nhẹ (-5).
    """
    if obs_pos is not None and robot_pos == obs_pos:
        return -1000.0
    if robot_pos == goal:
        return 1000.0

    score = -10.0 * _manhattan(robot_pos, goal)

    if obs_pos is not None:
        dist_obs = _manhattan(robot_pos, obs_pos)
        if dist_obs == 1:
            score -= 50.0
        elif dist_obs == 2:
            score -= 15.0

    r, c = robot_pos
    if env.grid[r][c] == CELL_RESTRICTED:
        score -= 5.0

    return score


def choose_move_alpha_beta(
    env: ResidentialEnvironment, robot_id: str, goal: Position, depth: int = 3
) -> Position:
    """
    [Thành viên A - Tuấn] Chọn bước đi an toàn bằng Alpha-Beta Pruning (AIMA Fig. 5.7).

    - Người chơi MAX: Robot (muốn điểm EVAL cao nhất: gần đích, né vật cản).
    - Người chơi MIN: Vật cản động gần nhất (giả định đi nước xấu nhất để cản đường robot).
    - Trả về tọa độ bước đi kế tiếp an toàn nhất (hoặc đứng yên nếu bị bao vây).
    - Độ phức tạp: Tốt nhất O(b^(d/2)), xấu nhất O(b^d) với b <= 5, d = depth.
    """
    if robot_id not in env.robots:
        raise KeyError(f"Unknown robot_id: {robot_id}")

    robot_pos = env.robots[robot_id].position
    if robot_pos == goal:
        return robot_pos

    obs_pos = _nearest_obstacle(env, robot_pos)

    def get_robot_actions(pos, current_obs):
        """Các ô kề đi được (không đi xuyên tường, không đâm vào vật cản hiện tại)."""
        actions = []
        for nxt in env.get_neighbors(pos, include_dynamic=False):
            if nxt != current_obs:
                actions.append(nxt)
        # Luôn cho phép đứng yên nếu bị bao vây
        actions.append(pos)
        return actions

    def get_obstacle_actions(current_obs):
        """Các ô vật cản động có thể di chuyển tới (hoặc đứng yên)."""
        if current_obs is None:
            return [None]
        actions = env.get_neighbors(current_obs, include_dynamic=False)
        actions.append(current_obs)
        return actions

    def max_value(r_pos, o_pos, remaining_depth, alpha, beta):
        # Kiểm tra điều kiện dừng (hết độ sâu, tới đích hoặc va chạm)
        if remaining_depth == 0 or r_pos == goal or (o_pos is not None and r_pos == o_pos):
            return evaluate_state(env, r_pos, goal, o_pos), r_pos

        v = float("-inf")
        best_move = r_pos

        for move in get_robot_actions(r_pos, o_pos):
            v2, _ = min_value(move, o_pos, remaining_depth - 1, alpha, beta)
            if v2 > v:
                v = v2
                best_move = move
                alpha = max(alpha, v)
            if v >= beta:
                return v, best_move

        return v, best_move

    def min_value(r_pos, o_pos, remaining_depth, alpha, beta):
        if remaining_depth == 0 or r_pos == goal or (o_pos is not None and r_pos == o_pos):
            return evaluate_state(env, r_pos, goal, o_pos), o_pos

        v = float("inf")
        best_obs_move = o_pos

        for o_move in get_obstacle_actions(o_pos):
            v2, _ = max_value(r_pos, o_move, remaining_depth - 1, alpha, beta)
            if v2 < v:
                v = v2
                best_obs_move = o_move
                beta = min(beta, v)
            if v <= alpha:
                return v, best_obs_move

        return v, best_obs_move

    _, chosen_move = max_value(robot_pos, obs_pos, max(1, depth), float("-inf"), float("inf"))
    return chosen_move
