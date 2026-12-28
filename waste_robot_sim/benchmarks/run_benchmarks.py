"""
Script chạy thực nghiệm tự động & xuất bảng CSV + biểu đồ PNG cho Chương 4 báo cáo.
Người phụ trách: [Thành viên A - Tuấn]

Cách chạy:
    .venv\\Scripts\\python.exe waste_robot_sim/benchmarks/run_benchmarks.py

Lưu ý:
- Tự động bỏ qua (SKIP) các thuật toán chưa cài đặt (NotImplementedError), nên chạy được
  ngay cho phần của Tuấn và tự động gộp đủ cả 12 thuật toán khi Duy merge phần của Duy.
"""

import csv
from pathlib import Path
import random
import sys
import time

# Đảm bảo import được core/ và algorithms/ khi chạy trực tiếp file này
SIM_ROOT = Path(__file__).resolve().parent.parent
if str(SIM_ROOT) not in sys.path:
    sys.path.insert(0, str(SIM_ROOT))

import matplotlib

matplotlib.use("Agg")  # Chế độ vẽ không cần mở cửa sổ GUI
import matplotlib.pyplot as plt

from algorithms.adversarial import choose_move_alpha_beta, choose_move_expectimax
from algorithms.complex_env import online_replan_step
from algorithms.csp import allocate_backtracking, allocate_forward_checking
from algorithms.informed import a_star, greedy_best_first
from algorithms.local_search import hill_climbing, simulated_annealing
from algorithms.uninformed import bfs, dfs
from core.dynamic_sim import step_dynamic_obstacles
from core.environment import ResidentialEnvironment

MAPS_DIR = SIM_ROOT / "maps"
RESULTS_DIR = Path(__file__).resolve().parent / "results"

MAP_SCENARIOS = [
    ("10x10", "map_small_10x10.json", (0, 1), (8, 8)),
    ("20x20", "map_medium_20x20.json", (0, 1), (18, 18)),
    ("30x30", "map_large_30x30.json", (0, 1), (28, 15)),
]


def _save_csv(filename, fieldnames, rows):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS_DIR / filename
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
    return out_path


def benchmark_pathfinding():
    """So sánh Nhóm 1 & 2: BFS, DFS, Greedy, A* trên 3 kích thước bản đồ."""
    print("\n=== 1. BENCHMARK PATHFINDING (Uninformed vs Informed) ===")
    algos = [
        ("BFS", bfs),
        ("DFS", dfs),
        ("Greedy", greedy_best_first),
        ("A*", a_star),
    ]
    rows = []

    for label, map_file, start, goal in MAP_SCENARIOS:
        env = ResidentialEnvironment.from_json(MAPS_DIR / map_file)
        for algo_name, fn in algos:
            try:
                res = fn(env, start, goal)
            except NotImplementedError:
                print(f"  [SKIP] {label} | {algo_name} (chưa cài đặt)")
                continue

            steps = max(0, len(res.path) - 1) if res.found else 0
            row = {
                "map": label,
                "algorithm": algo_name,
                "found": res.found,
                "steps": steps,
                "path_cost": round(res.path_cost, 2),
                "nodes_expanded": res.nodes_expanded,
                "runtime_ms": round(res.runtime_ms, 3),
            }
            rows.append(row)
            print(
                f"  {label:5s} | {algo_name:6s} | found={str(res.found):5s} | "
                f"steps={steps:3d} | cost={res.path_cost:6.1f} | "
                f"nodes={res.nodes_expanded:4d} | time={res.runtime_ms:6.3f} ms"
            )

    _save_csv(
        "pathfinding_benchmark.csv",
        ["map", "algorithm", "found", "steps", "path_cost", "nodes_expanded", "runtime_ms"],
        rows,
    )
    _plot_pathfinding(rows)
    return rows


def _plot_pathfinding(rows):
    if not rows:
        return
    maps = []
    algos = []
    for r in rows:
        if r["map"] not in maps:
            maps.append(r["map"])
        if r["algorithm"] not in algos:
            algos.append(r["algorithm"])

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    width = 0.8 / max(1, len(algos))
    x_indices = list(range(len(maps)))

    for idx, algo in enumerate(algos):
        offsets = [x + (idx - (len(algos) - 1) / 2.0) * width for x in x_indices]
        nodes_vals = []
        cost_vals = []
        for m in maps:
            match = None
            for r in rows:
                if r["map"] == m and r["algorithm"] == algo:
                    match = r
                    break
            nodes_vals.append(match["nodes_expanded"] if match else 0)
            cost_vals.append(match["path_cost"] if match else 0)

        axes[0].bar(offsets, nodes_vals, width=width, label=algo)
        axes[1].bar(offsets, cost_vals, width=width, label=algo)

    axes[0].set_title("So sánh số node mở rộng (Nodes Expanded)")
    axes[0].set_xticks(x_indices)
    axes[0].set_xticklabels(maps)
    axes[0].set_ylabel("Nodes Expanded")
    axes[0].legend()
    axes[0].grid(axis="y", linestyle="--", alpha=0.4)

    axes[1].set_title("So sánh tổng chi phí đường đi (Path Cost)")
    axes[1].set_xticks(x_indices)
    axes[1].set_xticklabels(maps)
    axes[1].set_ylabel("Total Path Cost")
    axes[1].legend()
    axes[1].grid(axis="y", linestyle="--", alpha=0.4)

    fig.tight_layout()
    out_png = RESULTS_DIR / "pathfinding_comparison.png"
    fig.savefig(out_png, dpi=150)
    plt.close(fig)
    print(f"  -> Đã xuất biểu đồ: {out_png}")


def benchmark_local_search():
    """So sánh Nhóm 3: Hill-Climbing vs Simulated Annealing."""
    print("\n=== 2. BENCHMARK LOCAL SEARCH (Tối ưu thứ tự thu gom) ===")
    algos = [
        ("Hill-Climbing", hill_climbing),
        ("Simulated-Annealing", simulated_annealing),
    ]
    rows = []

    for label, map_file, _, _ in MAP_SCENARIOS:
        env = ResidentialEnvironment.from_json(MAPS_DIR / map_file)
        # Cố tình đảo ngược thứ tự rác để tạo bài toán tối ưu rõ rệt
        trash_ids = list(reversed(list(env.trash_nodes.keys())))

        for algo_name, fn in algos:
            try:
                res = fn(env, "R1", trash_ids)
            except NotImplementedError:
                print(f"  [SKIP] {label} | {algo_name} (chưa cài đặt)")
                continue

            row = {
                "map": label,
                "algorithm": algo_name,
                "trash_count": len(trash_ids),
                "total_cost": round(res.total_cost, 2),
                "iterations": res.iterations,
                "runtime_ms": round(res.runtime_ms, 3),
            }
            rows.append(row)
            print(
                f"  {label:5s} | {algo_name:19s} | trash={len(trash_ids)} | "
                f"cost={res.total_cost:6.1f} | iter={res.iterations:3d} | "
                f"time={res.runtime_ms:6.3f} ms"
            )

    _save_csv(
        "local_search_benchmark.csv",
        ["map", "algorithm", "trash_count", "total_cost", "iterations", "runtime_ms"],
        rows,
    )
    return rows


def benchmark_csp():
    """So sánh Nhóm 4: CSP Backtracking vs Forward Checking."""
    print("\n=== 3. BENCHMARK CSP (Phân công đa robot) ===")
    algos = [
        ("Backtracking", allocate_backtracking),
        ("Forward-Checking", allocate_forward_checking),
    ]
    rows = []

    for label, map_file, _, _ in MAP_SCENARIOS:
        env = ResidentialEnvironment.from_json(MAPS_DIR / map_file)
        for algo_name, fn in algos:
            try:
                res = fn(env)
            except NotImplementedError:
                print(f"  [SKIP] {label} | {algo_name} (chưa cài đặt)")
                continue

            row = {
                "map": label,
                "algorithm": algo_name,
                "robots": len(env.robots),
                "trash": len(env.trash_nodes),
                "feasible": res.feasible,
                "backtracks": res.backtracks,
                "runtime_ms": round(res.runtime_ms, 3),
            }
            rows.append(row)
            print(
                f"  {label:5s} | {algo_name:16s} | feasible={str(res.feasible):5s} | "
                f"backtracks={res.backtracks:4d} | time={res.runtime_ms:6.3f} ms"
            )

    _save_csv(
        "csp_benchmark.csv",
        ["map", "algorithm", "robots", "trash", "feasible", "backtracks", "runtime_ms"],
        rows,
    )
    return rows


def benchmark_complex_and_adversarial():
    """Đánh giá Nhóm 5 & 6: Online Re-planning, Alpha-Beta Pruning, Expectimax trên map 10x10."""
    print("\n=== 4. BENCHMARK COMPLEX ENV & ADVERSARIAL ===")
    rows = []

    # 4a. Online Re-planning: mô phỏng robot đi từ (0, 1) -> (8, 8) có vật cản động di chuyển mỗi bước
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    goal = (8, 8)
    rng = random.Random(42)
    t0 = time.perf_counter()
    current_path = None
    replan_total = 0
    steps_taken = 0
    collisions = 0
    reached_goal = False

    for _ in range(60):
        if env.robots["R1"].position == goal:
            reached_goal = True
            break
        res = online_replan_step(env, "R1", goal, current_path=current_path)
        replan_total += int(res.metadata.get("replan_count", 0))
        if not res.found or len(res.path) < 2:
            break
        next_pos = res.path[1]
        env.robots["R1"].position = next_pos
        current_path = res.path[1:]
        steps_taken += 1
        step_dynamic_obstacles(env, rng=rng)
        if any(obs.position == env.robots["R1"].position for obs in env.dynamic_obstacles):
            collisions += 1

    runtime_ms = (time.perf_counter() - t0) * 1000.0
    row_online = {
        "algorithm": "Online-Replanning",
        "reached_goal": reached_goal,
        "steps": steps_taken,
        "replans": replan_total,
        "collisions": collisions,
        "runtime_ms": round(runtime_ms, 3),
    }
    rows.append(row_online)
    print(
        f"  Online-Replanning | reached={str(reached_goal):5s} | steps={steps_taken:2d} | "
        f"replans={replan_total:2d} | collisions={collisions} | time={runtime_ms:6.3f} ms"
    )

    # 4b. Adversarial: Alpha-Beta vs Expectimax
    for algo_name, fn in [
        ("Alpha-Beta", choose_move_alpha_beta),
        ("Expectimax", choose_move_expectimax),
    ]:
        env_adv = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
        rng_adv = random.Random(42)
        t0 = time.perf_counter()
        steps_adv = 0
        collisions_adv = 0
        reached_adv = False
        skipped = False

        for _ in range(40):
            if env_adv.robots["R1"].position == goal:
                reached_adv = True
                break
            try:
                nxt = fn(env_adv, "R1", goal, depth=3)
            except NotImplementedError:
                print(f"  [SKIP] {algo_name} (chưa cài đặt)")
                skipped = True
                break
            env_adv.robots["R1"].position = nxt
            steps_adv += 1
            step_dynamic_obstacles(env_adv, rng=rng_adv)
            if any(obs.position == env_adv.robots["R1"].position for obs in env_adv.dynamic_obstacles):
                collisions_adv += 1

        if not skipped:
            rt = (time.perf_counter() - t0) * 1000.0
            row_adv = {
                "algorithm": algo_name,
                "reached_goal": reached_adv,
                "steps": steps_adv,
                "replans": 0,
                "collisions": collisions_adv,
                "runtime_ms": round(rt, 3),
            }
            rows.append(row_adv)
            print(
                f"  {algo_name:17s} | reached={str(reached_adv):5s} | steps={steps_adv:2d} | "
                f"collisions={collisions_adv} | time={rt:6.3f} ms"
            )

    _save_csv(
        "complex_adversarial_benchmark.csv",
        ["algorithm", "reached_goal", "steps", "replans", "collisions", "runtime_ms"],
        rows,
    )
    return rows


def run_all_benchmarks():
    """Chạy toàn bộ 4 nhóm benchmark và lưu kết quả vào waste_robot_sim/benchmarks/results/."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    benchmark_pathfinding()
    benchmark_local_search()
    benchmark_csp()
    benchmark_complex_and_adversarial()
    print(f"\nHoàn tất! Toàn bộ file CSV & biểu đồ PNG đã lưu tại: {RESULTS_DIR}")


if __name__ == "__main__":
    run_all_benchmarks()
