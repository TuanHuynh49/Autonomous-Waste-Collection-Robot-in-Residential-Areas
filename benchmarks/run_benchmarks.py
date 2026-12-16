"""Script chạy thực nghiệm & xuất biểu đồ so sánh thuật toán (Ngày 10) - [Thành viên A]."""

from pathlib import Path

MAPS_DIR = Path(__file__).resolve().parent.parent / "maps"
RESULTS_DIR = Path(__file__).resolve().parent / "results"


def run_all_benchmarks() -> None:
    """TODO (Ngày 10): Chạy benchmark 6 nhóm thuật toán và lưu CSV + PNG vào benchmarks/results/."""
    print(f"Maps dir: {MAPS_DIR}")
    print(f"Results dir: {RESULTS_DIR}")
    print("TODO (Ngày 10): Cài đặt benchmark cho BFS, DFS, A*, Local Search, CSP, Complex & Adversarial.")


if __name__ == "__main__":
    run_all_benchmarks()
