# T6: Robot Tự Động Thu Gom Rác Trong Khu Dân Cư

Đồ án môn **Trí tuệ nhân tạo (ARIN230585)** — mô phỏng hệ thống robot tự động thu gom rác trong khu dân cư ứng dụng đủ 6 nhóm thuật toán AI.

Xem lộ trình chi tiết 14 ngày tại [PROJECT_PLAN_T6.md](PROJECT_PLAN_T6.md).

---

## 1. Phân Công Chi Tiết Theo Từng Thư Mục (Ai Làm Folder Nào?)

Để 2 thành viên làm song song không bị trùng file (tránh xung đột Git), quyền sở hữu từng thư mục được chia như sau:

| Thư mục / File | Người phụ trách | Nhiệm vụ cụ thể |
|---|---|---|
| `core/` | **Thành viên A** | Mô hình bản đồ lưới (`environment.py`), thực thể (`models.py`), hằng số (`config.py`), interface chuẩn (`interfaces.py`), luật pin/rác & vật cản động. |
| `maps/` | **Thành viên A** | Tạo và quản lý 4 bản đồ test chuẩn (`10x10`, `20x20`, `30x30`, bản đồ nhiều vật cản/nhiều robot) dưới dạng JSON. |
| `algorithms/uninformed/` | **Thành viên A** | Cài đặt **BFS, DFS, UCS** (`search.py`). |
| `algorithms/informed/` | **Thành viên A** | Cài đặt **Greedy Best-First, A\*** và thiết kế hàm heuristic (`search.py`). |
| `algorithms/complex_env/` | **Thành viên A** | Cài đặt **Online Re-planning, Partially Observable** (tầm nhìn cảm biến, tránh vật cản phát sinh) (`online_planner.py`). |
| `benchmarks/` | **Thành viên A** | Viết script chạy thực nghiệm tự động (`run_benchmarks.py`) và xuất bảng/biểu đồ so sánh vào `benchmarks/results/`. |
| `algorithms/local_search/` | **Thành viên B** | Cài đặt **Hill-Climbing, Simulated Annealing, Local Beam Search** tối ưu thứ tự gom rác (`optimizer.py`). |
| `algorithms/csp/` | **Thành viên B** | Cài đặt **Backtracking, Forward Checking / AC-3, Min-Conflicts** phân công nhiệm vụ cho nhiều robot (`allocator.py`). |
| `algorithms/adversarial/` | **Thành viên B** | Cài đặt **Minimax, Alpha-Beta Pruning, Expectimax** xử lý tác nhân gây cản trở (`adversarial_planner.py`). |
| `ui/` | **Thành viên B** | Xây dựng giao diện mô phỏng Pygame (`app.py`, `renderer.py`, `colors.py`): vẽ bản đồ, animation robot, đường đi, panel pin/rác, menu chọn thuật toán. |
| `main.py` | **Thành viên B** | Điểm khởi chạy ứng dụng chính, gọi `ui/app.py`. |
| `tests/` | **Cả 2 người** | Mỗi người tự viết unit test cho các thuật toán và module mình phụ trách (A test `core` + 3 nhóm của A; B test 3 nhóm của B). |
| `docs/` | **Cả 2 người** | Lưu báo cáo cuối kỳ, slide thuyết trình, sơ đồ PEAS và video demo dự phòng. |

> **Lưu ý quan trọng:** File `core/interfaces.py` là **hợp đồng dùng chung**. Nếu cần thêm/sửa trường dữ liệu trong `SearchResult`, `OptimizationResult`, `AllocationResult` hoặc các hàm của `ResidentialEnvironment`, hai người phải thống nhất trước khi đổi.

---

## 2. Cấu Trúc Thư Mục Dự Án

```text
Project/
├── main.py                              # [B] Entry point chạy ứng dụng mô phỏng
├── requirements.txt                     # Thư viện Python cần thiết
├── PROJECT_PLAN_T6.md                   # Lộ trình 14 ngày & phân công 2 thành viên
├── core/                                # [A] Khung lõi môi trường & interface chung
│   ├── config.py
│   ├── models.py
│   ├── environment.py
│   └── interfaces.py
├── algorithms/                          # 6 nhóm thuật toán AI
│   ├── uninformed/search.py             # [A] Nhóm 1: BFS, DFS, UCS
│   ├── informed/search.py               # [A] Nhóm 2: Greedy Best-First, A*
│   ├── local_search/optimizer.py        # [B] Nhóm 3: Hill-Climbing, Simulated Annealing, Local Beam
│   ├── csp/allocator.py                 # [B] Nhóm 4: Backtracking, Forward Checking/AC-3, Min-Conflicts
│   ├── complex_env/online_planner.py    # [A] Nhóm 5: Online Re-planning, Partially Observable
│   └── adversarial/adversarial_planner.py # [B] Nhóm 6: Minimax, Alpha-Beta, Expectimax
├── ui/                                  # [B] Giao diện mô phỏng Pygame
│   ├── colors.py
│   ├── renderer.py
│   └── app.py
├── maps/                                # [A] Bộ bản đồ test chuẩn (JSON)
│   └── map_small_10x10.json
├── benchmarks/                          # [A] Script chạy thực nghiệm & lưu biểu đồ
│   ├── run_benchmarks.py
│   └── results/
├── tests/                               # [A + B] Unit test các nhóm thuật toán
│   └── test_environment.py
└── docs/                                # [A + B] Báo cáo, slide, sơ đồ PEAS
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
python main.py
```

### Bước 3: Chạy kiểm thử (Unit Test)
```powershell
pytest
```

### Bước 4: Chạy thực nghiệm so sánh thuật toán (Benchmark)
```powershell
python -m benchmarks.run_benchmarks
```

---

## 4. Quy Trình Làm Việc Git Cho 2 Người

1. **Không push trực tiếp lên `main`:** Mỗi tính năng tạo 1 nhánh riêng theo tên người làm và module:
   - Thành viên A: `a/core-env`, `a/uninformed-informed`, `a/complex-env`, `a/benchmark`
   - Thành viên B: `b/gui-base`, `b/local-search`, `b/csp`, `b/adversarial`
2. **Trước khi code mỗi ngày:** Chạy `git pull origin main` để lấy code mới nhất.
3. **Sau khi xong 1 mục:** Chạy `pytest` đảm bảo không vỡ code cũ, sau đó tạo Pull Request để người còn lại review rồi mới merge vào `main`.
