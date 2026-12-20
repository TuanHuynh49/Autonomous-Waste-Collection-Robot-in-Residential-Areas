# T6: Robot Tự Động Thu Gom Rác Trong Khu Dân Cư

Đồ án môn **Trí tuệ nhân tạo (ARIN230585)** — mô phỏng hệ thống robot tự động thu gom rác trong khu dân cư ứng dụng đủ 6 nhóm thuật toán AI.

Xem lộ trình chi tiết 14 ngày & quy chuẩn code tại [PROJECT_PLAN_T6.md](PROJECT_PLAN_T6.md).

---

## 1. Phân Công Chi Tiết Theo Từng Thư Mục / File (Ai Làm Phần Nào?)

Toàn bộ source code của dự án được gom gọn trong thư mục **`waste_robot_sim/`**. Để 2 thành viên làm song song không bị trùng file (tránh xung đột Git), quyền sở hữu được chia như sau:

| Thư mục / File | Người phụ trách | Nhiệm vụ cụ thể |
|---|---|---|
| `waste_robot_sim/core/` | **Thành viên A** | Mô hình bản đồ lưới (`environment.py`), thực thể (`models.py`), hằng số (`config.py`), interface chuẩn (`interfaces.py`), quản lý pin/rác (`robot_controller.py`), vật cản động (`dynamic_sim.py`). |
| `waste_robot_sim/maps/` | **Thành viên A** | Tạo và quản lý các bản đồ test chuẩn (`10x10`, `20x20`, `30x30`...) dưới dạng JSON. |
| `waste_robot_sim/algorithms/uninformed.py` | **Thành viên A** | Cài đặt **BFS, DFS, UCS**. |
| `waste_robot_sim/algorithms/local_search.py` | **Thành viên A** | Cài đặt **Hill-Climbing, Simulated Annealing, Local Beam Search** tối ưu thứ tự gom rác. |
| `waste_robot_sim/algorithms/complex_env.py` | **Thành viên A** | Cài đặt **Online Re-planning, Partially Observable** (tầm nhìn cảm biến, tránh vật cản phát sinh). |
| `waste_robot_sim/benchmarks/` | **Thành viên A** | Viết script chạy thực nghiệm tự động (`run_benchmarks.py`) và xuất bảng/biểu đồ so sánh vào `results/`. |
| `waste_robot_sim/algorithms/informed.py` | **Thành viên B** | Cài đặt **Greedy Best-First, A\*** và thiết kế hàm heuristic. |
| `waste_robot_sim/algorithms/csp.py` | **Thành viên B** | Cài đặt **Backtracking, Forward Checking / AC-3, Min-Conflicts** phân công nhiệm vụ cho nhiều robot. |
| `waste_robot_sim/algorithms/adversarial.py` | **Thành viên B** | Cài đặt **Minimax, Alpha-Beta Pruning, Expectimax** xử lý tác nhân gây cản trở. |
| `waste_robot_sim/ui/` | **Thành viên B** | Xây dựng giao diện mô phỏng Pygame (`app.py`, `renderer.py`, `controls.py`, `colors.py`). |
| `waste_robot_sim/main.py` | **Thành viên B** | Điểm khởi chạy ứng dụng chính, gọi `ui/app.py`. |
| `waste_robot_sim/tests/` | **Cả 2 người** | Mỗi người tự viết unit test cho các module/thuật toán mình phụ trách. |
| `docs/` | **Cả 2 người** | Lưu báo cáo cuối kỳ, slide thuyết trình, sơ đồ PEAS và video demo dự phòng. |

> **Lưu ý quan trọng:** File `waste_robot_sim/core/interfaces.py` là **hợp đồng dùng chung**. Nếu cần thêm/sửa trường dữ liệu trong `SearchResult`, `OptimizationResult`, `AllocationResult` hoặc các hàm của `ResidentialEnvironment`, hai người phải thống nhất trước khi đổi.

---

## 2. Cấu Trúc Thư Mục Dự Án

```text
Project/
├── Information/                         # Tài liệu môn học, đề cương, sách, REPORT_OUTLINE_T6.md
├── docs/                                # [A + B] Báo cáo, slide, sơ đồ PEAS, video demo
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
    ├── algorithms/                      # 6 nhóm thuật toán AI (mỗi nhóm 1 file gọn)
    │   ├── uninformed.py                # [A] Nhóm 1: BFS, DFS, UCS
    │   ├── informed.py                  # [B] Nhóm 2: Greedy Best-First, A*
    │   ├── local_search.py              # [A] Nhóm 3: Hill-Climbing, Simulated Annealing, Local Beam
    │   ├── csp.py                       # [B] Nhóm 4: Backtracking, Forward Checking/AC-3, Min-Conflicts
    │   ├── complex_env.py               # [A] Nhóm 5: Online Re-planning, Partially Observable
    │   └── adversarial.py               # [B] Nhóm 6: Minimax, Alpha-Beta, Expectimax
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
