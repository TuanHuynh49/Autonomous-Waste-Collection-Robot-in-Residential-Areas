"""
Ứng dụng mô phỏng chính (Pygame Main Loop & SimulationSession)
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 2 - Ngày 4 (Feature 001 - Phase 3, 4, 5, 6) & Ngày 9

Nhiệm vụ cần làm trong file này:
1. Lớp SimulationSession quản lý trạng thái phiên chạy:
   - Tự quét danh sách file JSON trong maps/ (map_small_10x10.json, map_medium_20x20.json, ...).
   - Lưu env hiện tại, active_robot_id, selected_target, selected_algorithm, last_result.
   - Lưu tiến trình animation: explored_step, path_step, is_playing, steps_per_second (2..30), status_message.
2. Kết nối bộ điều phối thuật toán:
   - Phím/nút 1..5 gọi bfs, dfs, ucs (algorithms/uninformed/search.py) và greedy_best_first, a_star (algorithms/informed/search.py).
   - Click chuột trái vào 1 ô đi được trên lưới để đổi mục tiêu (selected_target) và chạy lại thuật toán.
3. Xử lý lỗi an toàn:
   - Nếu file bản đồ thiếu hoặc sai định dạng JSON -> hiển thị banner báo lỗi trên HUD, không crash app.
"""

from pathlib import Path

from core.environment import ResidentialEnvironment

DEFAULT_MAP = Path(__file__).resolve().parent.parent / "maps" / "map_small_10x10.json"


def run_app() -> None:
    """Khởi chạy mô phỏng (TODO [Thành viên B]: thay bằng vòng lặp Pygame ở Ngày 2)."""
    env = ResidentialEnvironment.from_json(DEFAULT_MAP)
    print(
        f"[T6 Simulator] Loaded map {env.rows}x{env.cols} | "
        f"Robots: {len(env.robots)} | Trash: {len(env.trash_nodes)} | "
        f"Dump stations: {len(env.dump_stations)} | Charge stations: {len(env.charge_stations)}"
    )
    print("TODO (Ngày 2): Khởi tạo cửa sổ Pygame trong ui/app.py và ui/renderer.py.")
