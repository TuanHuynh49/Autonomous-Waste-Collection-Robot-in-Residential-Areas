# T6: Robot Tự Động Thu Gom Rác Trong Khu Dân Cư

Đồ án môn **Trí tuệ nhân tạo (ARIN230585)** — mô phỏng hệ thống robot tự động thu gom rác trong khu dân cư ứng dụng đủ 6 nhóm thuật toán AI.

Xem lộ trình chi tiết 14 ngày & quy chuẩn code tại [PROJECT_PLAN_T6.md](PROJECT_PLAN_T6.md).

---

## 1. Phân Công Chi Tiết Theo Từng Thư Mục / Hàm (Cả 2 Làm Đủ 6 Nhóm)

Toàn bộ source code của dự án được gom gọn trong thư mục **`waste_robot_sim/`**. Mỗi nhóm chọn đúng **2 thuật toán trọng tâm**, chia đều **1 thuật toán cho Thành viên A (Tuấn) – 1 thuật toán cho Thành viên B (Duy)**:

| Thư mục / File | Thành viên A (Tuấn) | Thành viên B (Duy) |
|---|---|---|
| `waste_robot_sim/core/` | **Phụ trách chính** (bản đồ, robot, pin/rác, vật cản động) | Đọc & gọi dùng chung |
| `waste_robot_sim/maps/` | **Phụ trách chính** (bộ bản đồ JSON) | Dùng trên giao diện |
| `waste_robot_sim/benchmarks/` | **Phụ trách chính** (script thực nghiệm & biểu đồ) | Kiểm tra số liệu |
| `waste_robot_sim/ui/` & `main.py` | Hỗ trợ test hiển thị | **Phụ trách chính** (Pygame GUI, HUD, nút điều khiển) |
| `waste_robot_sim/algorithms/uninformed.py` | **`bfs`** | **`dfs`** |
| `waste_robot_sim/algorithms/informed.py` | **`greedy_best_first`** | **`manhattan_heuristic`**, **`a_star`** |
| `waste_robot_sim/algorithms/local_search.py` | **`hill_climbing`** | **`simulated_annealing`** |
| `waste_robot_sim/algorithms/csp.py` | **`allocate_backtracking`** | **`allocate_forward_checking`** |
| `waste_robot_sim/algorithms/complex_env.py` | **`online_replan_step`** | **`partially_observable_step`** |
| `waste_robot_sim/algorithms/adversarial.py` | **`choose_move_alpha_beta`** | **`choose_move_expectimax`** |
| `waste_robot_sim/tests/` | Viết test cho 6 thuật toán của A + `core/` | Viết test cho 6 thuật toán của B |
| `docs/` | Cùng viết báo cáo (`REPORT_OUTLINE_T6.md`) | Cùng viết báo cáo, làm slide & video demo |

> **Lưu ý quan trọng:** File `waste_robot_sim/core/interfaces.py` là **hợp đồng dùng chung**. Nếu cần thêm/sửa trường dữ liệu trong `SearchResult`, `OptimizationResult`, `AllocationResult` hoặc các hàm của `ResidentialEnvironment`, hai người phải thống nhất trước khi đổi.

---

## 2. Cấu Trúc Thư Mục Dự Án

```text
Project/
├── Information/                         # Tài liệu môn học, đề cương, sách giáo khoa
├── docs/                                # [A + B] Khung báo cáo (REPORT_OUTLINE_T6.md), slide, sơ đồ PEAS, video demo
├── specs/                               # Đặc tả thiết kế (Spec Kit: spec, plan, tasks)
├── README.md                            # File hướng dẫn này
├── PROJECT_PLAN_T6.md                   # Lộ trình 14 ngày, phân công & quy chuẩn code
├── requirements.txt                     # Thư viện Python cần thiết
├── pytest.ini                           # Cấu hình pytest tự trỏ vào waste_robot_sim/
└── waste_robot_sim/                     # Toàn bộ mã nguồn Project T6
    ├── main.py                          # [B] Entry point chạy ứng dụng mô phỏng
    ├── core/                            # [A] Khung lõi môi trường & interface chung
    │   ├── config.py
    │   ├── models.py
    │   ├── environment.py
    │   ├── interfaces.py
    │   ├── robot_controller.py
    │   └── dynamic_sim.py
    ├── algorithms/                      # 6 nhóm thuật toán AI (mỗi nhóm 2 thuật toán: 1 cho A, 1 cho B)
    │   ├── uninformed.py                # [A] BFS | [B] DFS
    │   ├── informed.py                  # [A] Greedy Best-First | [B] A* + heuristic
    │   ├── local_search.py              # [A] Hill-Climbing | [B] Simulated Annealing
    │   ├── csp.py                       # [A] Backtracking | [B] Forward Checking
    │   ├── complex_env.py               # [A] Online Re-planning | [B] Partially Observable
    │   └── adversarial.py               # [A] Alpha-Beta Pruning | [B] Expectimax
    ├── ui/                              # [B] Giao diện mô phỏng Pygame
    │   ├── colors.py
    │   ├── controls.py
    │   ├── renderer.py
    │   └── app.py
    ├── maps/                            # [A] Bộ bản đồ test chuẩn (JSON)
    │   ├── map_small_10x10.json
    │   └── map_medium_20x20.json
    ├── benchmarks/                      # [A] Script chạy thực nghiệm & lưu biểu đồ
    │   ├── run_benchmarks.py
    │   └── results/
    └── tests/                           # [A + B] Unit test
        ├── test_environment.py
        ├── test_uninformed.py
        ├── test_informed.py
        ├── test_local_search.py
        ├── test_csp.py
        ├── test_complex_env.py
        └── test_adversarial.py
```

---

## 3. Hướng Dẫn Cài Đặt & Chạy Thử

### Bước 1: Tạo môi trường ảo và cài thư viện
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Bước 2: Chạy ứng dụng mô phỏng
```powershell
python waste_robot_sim/main.py
```

### Bước 3: Chạy kiểm thử (Unit Test)
```powershell
pytest -v
```

### Bước 4: Chạy thực nghiệm so sánh thuật toán (Benchmark)
```powershell
python waste_robot_sim/benchmarks/run_benchmarks.py
```

---

## 4. Quy Trình Làm Việc Git Cho 2 Người

1. **Không push trực tiếp lên `main`:** Mỗi tính năng tạo 1 nhánh riêng theo tên người làm và module (VD: `Tuan`, `Duy`, hoặc `a/uninformed`, `b/gui-mvp`).
2. **Trước khi code mỗi ngày:** Chạy `git pull origin main` để lấy code mới nhất.
3. **Sau khi xong 1 mục:** Chạy `pytest -v` đảm bảo không vỡ code cũ, sau đó tạo Pull Request để người còn lại review rồi mới merge vào `main`.
