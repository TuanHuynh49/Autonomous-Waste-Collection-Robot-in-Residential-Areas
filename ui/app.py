"""Ứng dụng mô phỏng chính - [Thành viên B]."""

from pathlib import Path

from core.environment import ResidentialEnvironment

DEFAULT_MAP = Path(__file__).resolve().parent.parent / "maps" / "map_small_10x10.json"


def run_app() -> None:
    """Khởi chạy mô phỏng (hiện tại kiểm tra load bản đồ mẫu, TODO: gắn vòng lặp Pygame ở Ngày 2)."""
    env = ResidentialEnvironment.from_json(DEFAULT_MAP)
    print(
        f"[T6 Simulator] Loaded map {env.rows}x{env.cols} | "
        f"Robots: {len(env.robots)} | Trash: {len(env.trash_nodes)} | "
        f"Dump stations: {len(env.dump_stations)} | Charge stations: {len(env.charge_stations)}"
    )
    print("TODO (Ngày 2): Khởi tạo cửa sổ Pygame trong ui/app.py và ui/renderer.py.")
