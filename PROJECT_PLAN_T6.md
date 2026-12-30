# Kế Hoạch Thực Hiện Project T6 (14 Ngày – 2 Thành Viên)

**Đề tài:** T6 – Robot tự động thu gom rác trong khu dân cư  
**Môn học:** Trí tuệ nhân tạo (ARIN230585)  
**Thời gian thực hiện:** 2 tuần (14 ngày)  
**Quy mô nhóm:** 2 thành viên (**Thành viên A** & **Thành viên B**)

---

## 1. Phân Công Trách Nhiệm Tổng Thể (Chia Đều 50/50 – Cả 2 Làm Đủ 6 Nhóm)

Mỗi nhóm thuật toán chọn đúng **2 thuật toán trọng tâm, dễ hiểu và dễ so sánh nhất** (tổng 12 thuật toán). Trong **mỗi nhóm**, mỗi thành viên phụ trách **1 thuật toán** để cả hai đều nắm vững đủ 6/6 nhóm khi vấn đáp (Q&A):

| # | Nhóm thuật toán / Hạng mục | Thành viên A (Tuấn) | Thành viên B (Duy) |
|---|---|---|---|
| **Hạ tầng** | Lõi, Bản đồ, GUI & Benchmark | `core/`, `maps/`, `benchmarks/` | `ui/`, `main.py` |
| **Nhóm 1** | **Uninformed Search** (`uninformed.py`) | **BFS** (Breadth-First Search) | **DFS** (Depth-First Search) |
| **Nhóm 2** | **Informed Search** (`informed.py`) | **Greedy Best-First Search** | **A\*** (A-Star Search + heuristic) |
| **Nhóm 3** | **Local Search** (`local_search.py`) | **Hill-Climbing** | **Simulated Annealing** |
| **Nhóm 4** | **Constraint Satisfaction – CSP** (`csp.py`) | **Backtracking Search** | **Forward Checking** |
| **Nhóm 5** | **Complex Environment** (`complex_env.py`) | **Online Re-planning** (lập lại đường khi gặp vật cản bất ngờ) | **Partially Observable** (cảm biến bán kính `R`, cập nhật bản đồ dần) |
| **Nhóm 6** | **Adversarial Search** (`adversarial.py`) | **Minimax + Alpha-Beta Pruning** | **Expectimax** |
| **Báo cáo** | Report & Bảo vệ | Ch. 1 (PEAS), phần 6 thuật toán của A (Ch. 2), Ch. 4 (Thực nghiệm) | Phần 6 thuật toán của B (Ch. 2), Ch. 3 (GUI), Ch. 5 (Đạo đức CLO2), Slide & Video |

---

## 2. Cấu Trúc Thư Mục & Phân Công Ai Làm File / Hàm Nào

Toàn bộ source code được gom gọn trong **`waste_robot_sim/`**, còn tài liệu lý thuyết & báo cáo giữ nguyên ở gốc (`Information/`, `docs/`, `specs/`). Trong mỗi file thuật toán, A và B code **2 hàm riêng biệt** để hạn chế xung đột Git:

| Thư mục / File | Thành viên A (Tuấn) | Thành viên B (Duy) |
|---|---|---|
| `waste_robot_sim/core/` | **Phụ trách chính** (`config`, `models`, `environment`, `interfaces`, `robot_controller`, `dynamic_sim`) | Đọc & gọi dùng chung |
| `waste_robot_sim/maps/` | **Phụ trách chính** (`map_small_10x10.json`, `map_medium_20x20.json`...) | Sử dụng trên GUI |
| `waste_robot_sim/ui/` & `main.py` | Hỗ trợ test hiển thị | **Phụ trách chính** (`app`, `renderer`, `controls`, `colors`, `main.py`) |
| `waste_robot_sim/benchmarks/` | **Phụ trách chính** (`run_benchmarks.py` & biểu đồ `results/`) | Kiểm tra số liệu |
| `waste_robot_sim/algorithms/uninformed/` | `bfs.py` (`bfs`) | `dfs.py` (`dfs`) |
| `waste_robot_sim/algorithms/informed/` | `greedy.py` (`greedy_best_first`) | `a_star.py` (`a_star`), `heuristics.py` |
| `waste_robot_sim/algorithms/local_search/` | `hill_climbing.py` (`hill_climbing`) | `simulated_annealing.py` (`simulated_annealing`) |
| `waste_robot_sim/algorithms/csp/` | `backtracking.py` (`allocate_backtracking`) | `forward_checking.py` (`allocate_forward_checking`) |
| `waste_robot_sim/algorithms/complex_env/` | `online_replanning.py` (`online_replan_step`) | `partially_observable.py` (`partially_observable_step`) |
| `waste_robot_sim/algorithms/adversarial/` | `alpha_beta.py` (`choose_move_alpha_beta`) | `expectimax.py` (`choose_move_expectimax`) |
| `waste_robot_sim/tests/` | Viết test cho 6 thuật toán của A + `core/` | Viết test cho 6 thuật toán của B |
| `docs/` & `Information/` | `Information/` giữ đề cương & sách gốc; `docs/REPORT_OUTLINE_T6.md` cùng viết | Cùng viết báo cáo, làm slide & video demo |

> **Lưu ý:** File `waste_robot_sim/core/interfaces.py` là chuẩn giao tiếp chung giữa 2 người — chỉ sửa khi cả hai cùng thống nhất. Khi 2 người cùng sửa 1 file trong `algorithms/`, mỗi người chỉ sửa đúng hàm của mình và nhớ `git pull origin main` trước khi merge để không đụng dòng nhau.

---

## 3. Lộ Trình Chi Tiết Từng Ngày

### TUẦN 1: XÂY DỰNG LÕI & 4 NHÓM THUẬT TOÁN NỀN

#### Ngày 1: Khởi động, Phân tích bài toán & Chốt thiết kế
- **Cùng làm:**
  - [x] Đọc kỹ yêu cầu đề T6 và đề cương môn học; chốt công nghệ (khuyên dùng **Python 3 + Pygame + Matplotlib**).
  - [x] Tạo Git repository (GitHub/GitLab), thống nhất cấu trúc thư mục (`core/`, `algorithms/`, `ui/`, `maps/`, `benchmarks/`).
  - [x] Thống nhất luật mô phỏng: chi phí di chuyển, mức tiêu hao pin, dung tích thùng rác, điểm tập kết, trạm sạc, khu vực hạn chế/nguy hiểm.
  - [x] Chốt **interface chuẩn** cho các thuật toán (input: trạng thái bản đồ, danh sách robot & điểm rác; output: lộ trình/phân công + metrics gồm `time_ms`, `nodes_expanded`, `path_cost`, `energy_used`).
- **Thành viên A:** Viết bản nháp mô tả PEAS, phân loại môi trường và đặc tả biểu diễn trạng thái.
- **Thành viên B:** Khởi tạo khung project, cài đặt thư viện (`requirements.txt`) và phác thảo bố cục màn hình GUI.
- **Đầu ra ngày 1:** Repo Git sẵn sàng + tài liệu chốt luật mô phỏng & interface.

#### Ngày 2: Xây dựng Core Environment & Khung hiển thị cơ bản
- **Thành viên A:**
  - [x] Code lớp `GridMap`, `Robot` (vị trí, pin, dung tích rác), `TrashNode`, `DumpStation`, `ChargeStation`, `Obstacle` (tĩnh & động).
  - [x] Tạo **3 bản đồ test chuẩn** (nhỏ `10x10`, vừa `20x20`, lớn `30x30`, có khu vực nguy hiểm & nhiều robot) lưu dạng JSON.
- **Thành viên B:**
  - [x] Dựng cửa sổ Pygame cơ bản đọc dữ liệu từ `GridMap` và vẽ được lưới, tường, điểm rác, điểm tập kết, trạm sạc và robot.
  - [x] Tạo cơ chế chạy từng bước (step-by-step) và di chuyển robot theo 1 đường đi mẫu.
- **Đầu ra ngày 2:** Chạy được ứng dụng mô phỏng tối giản với 3 bản đồ chuẩn.

#### Ngày 3: Nhóm 1 – Uninformed Search (`BFS` & `DFS`)
- **Thành viên A (Tuấn):**
  - [x] Cài đặt **`bfs`** trong `waste_robot_sim/algorithms/uninformed/bfs.py` (dùng `deque`, trả về `SearchResult` đầy đủ `visited_order`, `path_cost`, `nodes_expanded`, `runtime_ms`).
  - [x] Viết unit test cho BFS trong `waste_robot_sim/tests/test_uninformed.py`.
- **Thành viên B (Duy):**
  - [x] Cài đặt **`dfs`** (dạng lặp dùng stack, chống lặp) trong `waste_robot_sim/algorithms/uninformed/dfs.py`.
  - [x] Viết unit test cho DFS trong `waste_robot_sim/tests/test_uninformed.py` và nối BFS/DFS lên giao diện Pygame.
- **Đầu ra ngày 3:** Xong Nhóm 1 (BFS & DFS), cả 2 người cùng test và so sánh trực quan.

#### Ngày 4: Nhóm 2 – Informed Search (`Greedy` & `A*`)
- **Thành viên A (Tuấn):**
  - [x] Cài đặt **`greedy_best_first`** trong `waste_robot_sim/algorithms/informed/greedy.py` + viết test trong `tests/test_informed.py`.
- **Thành viên B (Duy):**
  - [x] Cài đặt **`manhattan_heuristic`** và **`a_star`** trong `waste_robot_sim/algorithms/informed/a_star.py` + viết test kiểm chứng A\* tối ưu chi phí (tránh khu nguy hiểm) và duyệt ít node hơn BFS.
  - [x] Nối đủ 4 thuật toán (BFS, DFS, Greedy, A\*) lên giao diện Pygame (`ui/app.py`, `ui/renderer.py`).
- **Đầu ra ngày 4:** Hoàn thành Nhóm 1 & Nhóm 2, demo so sánh trực quan 4 thuật toán tìm đường.

#### Ngày 5: Nhóm 3 – Local Search (`Hill-Climbing` & `Simulated Annealing`)
- **Thành viên A (Tuấn):**
  - [x] Cài đặt **`hill_climbing`** (tối ưu thứ tự ghé thăm điểm rác dùng swap) trong `waste_robot_sim/algorithms/local_search/hill_climbing.py` + test.
  - [x] Hoàn thiện `core/robot_controller.py` (tự về điểm tập kết đổ rác khi đầy, về trạm sạc khi pin yếu).
- **Thành viên B (Duy):**
  - [x] Cài đặt **`simulated_annealing`** (có lịch giảm nhiệt để thoát cực trị địa phương) trong `waste_robot_sim/algorithms/local_search/simulated_annealing.py` + test so sánh với Hill-Climbing.
- **Đầu ra ngày 5:** Hoàn thành Nhóm 3 (Hill-Climbing vs Simulated Annealing) & logic quản lý pin/rác.

#### Ngày 6: Nhóm 4 – Constraint Satisfaction (`Backtracking` & `Forward Checking`)
- **Thành viên A (Tuấn):**
  - [x] Mô hình hóa ràng buộc CSP (dung tích rác, mức pin, phạm vi) và cài đặt **`allocate_backtracking`** trong `waste_robot_sim/algorithms/csp/backtracking.py` + test.
  - [x] Chuẩn bị `core/dynamic_sim.py` (mô phỏng người đi bộ, phương tiện di chuyển) cho Tuần 2.
- **Thành viên B (Duy):**
  - [x] Cài đặt **`allocate_forward_checking`** trong `waste_robot_sim/algorithms/csp/forward_checking.py` + test chứng minh số lần quay lui (`backtracks`) ít hơn Backtracking thường.
- **Cùng làm (Cuối ngày 6 – Milestone Tuần 1):**
  - [x] Merge code vào nhánh `main`, đảm bảo **4/6 nhóm (8 thuật toán)** chạy ổn định và qua `pytest`.

---

### TUẦN 2: MÔI TRƯỜNG PHỨC TẠP, ĐỐI KHÁNG, THỰC NGHIỆM & BÁO CÁO

#### Ngày 7: Nhóm 5 – Complex Environment (`Online Re-planning` & `Partially Observable`)
- **Thành viên A (Tuấn):**
  - [x] Cài đặt **`online_replan_step`** trong `waste_robot_sim/algorithms/complex_env/online_replanning.py`: khi xuất hiện vật cản động hoặc đường bị chặn trên lộ trình cũ, lập lại đường đi an toàn.
- **Thành viên B (Duy):**
  - [x] Cài đặt **`partially_observable_step`** trong `waste_robot_sim/algorithms/complex_env/partially_observable.py`: robot chỉ quan sát trong bán kính `sensor_radius`, cập nhật dần bản đồ nội bộ khi di chuyển.
- **Đầu ra ngày 7:** Hoàn thành Nhóm 5 + test `tests/test_complex_env.py`.

#### Ngày 8: Nhóm 6 – Adversarial Search (`Alpha-Beta Pruning` & `Expectimax`)
- **Thành viên A (Tuấn):**
  - [x] Xây dựng hàm đánh giá trạng thái (`evaluate_state`) và cài đặt **`choose_move_alpha_beta`** (Minimax + cắt tỉa Alpha-Beta cho kịch bản tác nhân cản trở xấu nhất) trong `waste_robot_sim/algorithms/adversarial/alpha_beta.py`.
- **Thành viên B (Duy):**
  - [x] Cài đặt **`choose_move_expectimax`** (tác nhân cản trở di chuyển theo xác suất ngẫu nhiên) trong `waste_robot_sim/algorithms/adversarial/expectimax.py` + test so sánh độ an toàn với Alpha-Beta.
- **Đầu ra ngày 8:** Hoàn thành đủ **6/6 nhóm (12 thuật toán)** theo đúng yêu cầu đề T6.

#### Ngày 9: Tích hợp toàn hệ thống & Hoàn thiện GUI (Feature Freeze)
- **Thành viên A:**
  - [x] Chuẩn hóa toàn bộ pipeline kết hợp (VD: CSP phân công → Local Search sắp xếp thứ tự → A\*/Online Search dẫn đường → Adversarial xử lý khi gặp tác nhân cản trở gần).
  - [x] Hỗ trợ xử lý kết nối giữa các thuật toán và lớp `Environment`.
- **Thành viên B:**
  - [x] Hoàn thiện giao diện điều khiển: menu chọn bản đồ, chọn thuật toán / chế độ demo cho từng nhóm trong 6 nhóm, thanh chỉnh tốc độ, nút Start/Pause/Reset.
  - [x] Hiển thị trực quan panel thông số thời gian thực: mức pin, lượng rác hiện tại/tối đa, tổng quãng đường, số node mở rộng, trạng thái robot.
- **Cùng làm (Cuối ngày 9 – Feature Freeze):**
  - [x] Chạy thử toàn bộ 6 chế độ demo trên 1 giao diện thống nhất.

#### Ngày 10: Chạy Thực nghiệm, Benchmark & Vẽ biểu đồ
- **Thành viên A:**
  - [x] Viết script benchmark chạy tự động trên nhiều kích thước bản đồ và mức độ phức tạp (tĩnh/động, ít/nhiều robot).
  - [x] Thu thập bảng số liệu chuẩn (thời gian chạy, số node duyệt, độ dài đường đi, năng lượng tiêu thụ, số lần va chạm/hoàn thành) cho đủ **12 thuật toán**.
  - [x] Xuất biểu đồ so sánh bằng `matplotlib` (lưu ảnh PNG chất lượng cao cho báo cáo & slide).
- **Thành viên B:**
  - [x] Kiểm thử giao diện trên các kịch bản edge-case: nhiều robot cùng đi vào ngõ hẹp (deadlock), điểm rác bị bao vây, robot hết pin giữa đường, rác vượt tải trọng (`test_ui_session.py`).
  - [x] Ghi nhận danh sách bug và fix các lỗi hiển thị/logic.
- **Đầu ra ngày 10:** Bộ số liệu + biểu đồ thực nghiệm hoàn chỉnh.

#### Ngày 11: Fix Bug Triệt Để & Đóng Gói Source Code (Code Freeze)
- **Thành viên A:**
  - [x] Fix toàn bộ bug thuật toán và edge-case phát hiện ở ngày 10.
  - [x] Dọn dẹp code, thêm comment giải thích rõ các hàm thuật toán chính (đơn giản hóa Python + bám mã giả AIMA 2020).
- **Thành viên B:**
  - [x] Fix toàn bộ bug GUI, hoàn thiện trải nghiệm người dùng khi demo.
  - [x] Viết file `README.md` chi tiết (cách cài môi trường, lệnh chạy app, lệnh chạy benchmark, cấu trúc thư mục).
- **Cùng làm (Cuối ngày 11 – Code Freeze):**
  - [x] Đóng băng code (**70/70 unit test `pytest` pass**), không thêm tính năng mới để tránh phát sinh lỗi sát ngày nộp.

#### Ngày 12: Viết Báo Cáo Cuối Kỳ (Bản hoàn chỉnh)
- **Thành viên A:**
  - [x] Viết Chương 1: Giới thiệu đề tài, mô hình hóa bài toán (PEAS, 7 tính chất môi trường, 6 thành phần Search Problem).
  - [x] Viết cơ sở lý thuyết & cài đặt cho 6 thuật toán mình phụ trách (BFS, Greedy, Hill-Climbing, Backtracking, Online Re-planning, Alpha-Beta).
  - [ ] Cập nhật nốt số liệu 6 thuật toán của Duy (vừa chạy benchmark xong) & chèn biểu đồ vào Chương 4 Google Docs.
- **Thành viên B:**
  - [ ] Viết cơ sở lý thuyết & cài đặt cho 6 thuật toán mình phụ trách (DFS, A\*, Simulated Annealing, Forward Checking, Partially Observable, Expectimax).
  - [ ] Viết mục Thiết kế kiến trúc hệ thống & hướng dẫn sử dụng sản phẩm mô phỏng (kèm ảnh chụp màn hình GUI).
  - [ ] Viết mục **Đạo đức & An toàn AI (CLO2)**: an toàn cho người đi bộ/trẻ em, bảo vệ quyền riêng tư hình ảnh trong khu dân cư, trách nhiệm pháp lý khi xảy ra sự cố, kết luận & hướng phát triển.
- **Đầu ra ngày 12:** Bản thảo đầy đủ 100% nội dung báo cáo.

#### Ngày 13: Rà soát Báo cáo, Làm Slide & Quay Video Demo Dự Phòng
- **Thành viên A:**
  - [ ] Đọc soát chéo phần viết của B, chuẩn hóa định dạng báo cáo (mục lục, danh mục hình/bảng, trích dẫn tài liệu tham khảo chuẩn, đảm bảo không đạo văn).
  - [ ] Xuất file báo cáo PDF cuối cùng.
- **Thành viên B:**
  - [ ] Thiết kế Slide thuyết trình (15–20 slide: ngắn gọn, nhiều hình ảnh, sơ đồ, biểu đồ so sánh).
  - [ ] Quay sẵn **1 video demo dự phòng** (2–3 phút) chạy mượt đủ 6 nhóm thuật toán phòng trường hợp máy chiếu/laptop gặp sự cố.
- **Đầu ra ngày 13:** Báo cáo PDF + Slide + Video demo backup.

#### Ngày 14: Tổng Duyệt (Dry-run) & Ôn Tập Vấn Đáp (Q&A)
- **Cùng làm:**
  - [ ] Chạy thử thuyết trình + demo trực tiếp, căn đúng thời lượng quy định.
  - [ ] **Học chéo kiến thức:** A giảng lại nhanh 3 nhóm thuật toán của A cho B và ngược lại (tránh trường hợp giảng viên hỏi chéo phần của người kia).
  - [ ] Luyện trả lời các câu hỏi vấn đáp trọng tâm:
    1. Hàm heuristic của A\* có *admissible* (chấp nhận được) không? Vì sao?
    2. Làm sao Local Search tránh bị kẹt ở cực trị địa phương?
    3. Các ràng buộc trong CSP là gì? Forward Checking / AC-3 giúp giảm không gian tìm kiếm như thế nào?
    4. Khi vật cản mới xuất hiện bất ngờ, robot xử lý ra sao?
    5. Khi nào nên dùng Alpha-Beta Pruning, khi nào nên dùng Expectimax trong khu dân cư?
    6. Các vấn đề đạo đức/an toàn nào cần lưu ý khi triển khai robot này ngoài thực tế?
  - [ ] Nộp bài đúng hạn (Source code + Báo cáo + Slide).

---

## 4. Quy Chuẩn Code & Những Điều Bắt Buộc Thống Nhất Giữa 2 Người

> **Mục này dành cho cả 2 thành viên đọc kỹ trước khi viết dòng code đầu tiên** để ghép code giữa `core/`, `algorithms/` và `ui/` chạy ngay lập tức không bị lỗi vặt.

### 4.1. Quy chuẩn đặt tên (PEP 8)
| Đối tượng | Quy chuẩn | Ví dụ chuẩn trong project |
|---|---|---|
| **Thư mục & File** | `snake_case` | `online_planner.py`, `test_uninformed.py`, `map_small_10x10.json` |
| **Class / Dataclass** | `PascalCase` | `ResidentialEnvironment`, `SimulationRenderer`, `SearchResult` |
| **Hàm & Biến** | `snake_case` | `a_star`, `manhattan_heuristic`, `visited_order`, `nodes_expanded` |
| **Hằng số** | `UPPER_SNAKE_CASE` | `CELL_WALL`, `DEFAULT_STEP_COST`, `DIRECTIONS_4` |
| **Hàm Unit Test** | `test_<thuat_toan>_<tinh_huong>` | `test_a_star_matches_ucs_optimal_cost`, `test_ucs_avoids_restricted_zone` |

### 4.2. Quy ước Tọa độ, Hướng đi & Mã ô bản đồ (Cực kỳ quan trọng)
- **Tọa độ luôn là `(row, col)` (hàng trước, cột sau):**
  - Gốc `(0, 0)` nằm ở góc trên bên trái.
  - **KHÔNG** dùng `(x, y)` trong `core/` và `algorithms/`. Chỉ chuyển sang tọa độ pixel `(x = col * cell_size, y = row * cell_size)` bên trong `ui/renderer.py` và `ui/app.py`.
- **Thứ tự 4 hướng chuẩn:** Dùng `DIRECTIONS_4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]` (Lên, Xuống, Trái, Phải) từ `core/config.py`. Không đi chéo để đảm bảo Manhattan heuristic của A\* luôn *admissible*.
- **Mã ô chuẩn (`core/config.py`):**
  - `0` (`CELL_EMPTY`): đường thường — chi phí bước đi `1.0`
  - `1` (`CELL_WALL`): tường / nhà dân — không đi qua được
  - `2` (`CELL_RESTRICTED`): khu vực hạn chế / nguy hiểm — chi phí bước đi `5.0`
  - `3` (`CELL_DUMP`): điểm tập kết rác — chi phí `1.0`
  - `4` (`CELL_CHARGE`): trạm sạc pin — chi phí `1.0`

### 4.3. Hợp đồng Chữ ký Hàm & Kiểu Trả Về (KHÔNG tự ý đổi)
Tất cả các hàm dưới đây đã được tạo sẵn trong code; nếu muốn đổi tham số hoặc kiểu trả về phải báo người còn lại trước:

| Thư mục nhóm | File & hàm của A (Tuấn) | File & hàm của B (Duy) | Kiểu trả về |
|---|---|---|---|
| `waste_robot_sim/algorithms/uninformed/` | `bfs.py`: `bfs(env, start, goal)` | `dfs.py`: `dfs(env, start, goal)` | `SearchResult` |
| `waste_robot_sim/algorithms/informed/` | `greedy.py`: `greedy_best_first(env, start, goal)` | `a_star.py`: `a_star(env, start, goal)` (`heuristics.py`) | `SearchResult` |
| `waste_robot_sim/algorithms/local_search/` | `hill_climbing.py`: `hill_climbing(env, robot_id, trash_ids)` | `simulated_annealing.py`: `simulated_annealing(env, robot_id, trash_ids)` | `OptimizationResult` |
| `waste_robot_sim/algorithms/csp/` | `backtracking.py`: `allocate_backtracking(env)` | `forward_checking.py`: `allocate_forward_checking(env)` | `AllocationResult` |
| `waste_robot_sim/algorithms/complex_env/` | `online_replanning.py`: `online_replan_step(env, robot_id, goal)` | `partially_observable.py`: `partially_observable_step(env, robot_id, goal, known_grid)` | `SearchResult` |
| `waste_robot_sim/algorithms/adversarial/` | `alpha_beta.py`: `choose_move_alpha_beta(env, robot_id, goal, depth=3)` | `expectimax.py`: `choose_move_expectimax(env, robot_id, goal, depth=3)` | `Position` |

**Quy ước giá trị bên trong `SearchResult` (`core/interfaces.py`):**
- `path`: danh sách đầy đủ `[start, ..., goal]`; rỗng `[]` nếu `found=False`; bằng `[start]` nếu `start == goal`.
- `path_cost`: tổng `env.step_cost(cell)` cho mọi ô đi vào `path[1:]` (bằng `0.0` nếu `start == goal` hoặc `found=False`).
- `visited_order`: danh sách tọa độ các ô theo đúng thứ tự mở rộng (để GUI vẽ sóng duyệt).
- `nodes_expanded`: bằng `len(visited_order)`.
- `runtime_ms`: đo thuần thời gian thuật toán bằng `(time.perf_counter() - t0) * 1000` (không dính thời gian vẽ GUI).

### 4.4. Quy ước Tương thích Python, Kiến trúc & Docstring
- **Tương thích Python 3.8 / 3.9:** Dùng `Optional[T]`, `Union[A, B]`, `List[T]`, `Dict[K, V]` từ module `typing`. **KHÔNG** dùng cú pháp `X | Y` của Python 3.10+ để tránh lỗi `TypeError` trên máy chạy Python 3.9.
- **Chiều import bắt buộc (chống phụ thuộc vòng):**
  - `core/` **KHÔNG** import từ `algorithms/` hoặc `ui/`.
  - `algorithms/` chỉ import từ `core/` (và gọi `a_star` khi cần) — **TUYỆT ĐỐI KHÔNG** import `pygame` hay `ui/` để `pytest` và `benchmarks/` chạy được không cần mở cửa sổ.
  - `ui/` được phép import từ `core/` và `algorithms/`.
- **Docstring phục vụ vấn đáp (Q&A):** Mỗi hàm thuật toán chính phải có docstring ngắn ghi rõ: (1) cấu trúc dữ liệu dùng, (2) công thức heuristic/đánh giá (nếu có), và (3) độ phức tạp thời gian / không gian `O(...)`.

---

## 5. Quy Ước Làm Việc Nhóm & Git (2 Người)
1. **Sync nhanh 15 phút mỗi tối:** Báo cáo 3 ý ngắn (Hôm nay xong gì – Ngày mai làm gì – Đang vướng chỗ nào).
2. **Quy ước nhánh Git:** Không push trực tiếp lên `main`. Tạo nhánh theo tên người làm + tính năng:
   - Thành viên A: `a/core-maps`, `a/uninformed`, `a/local-search`, `a/complex-env`, `a/benchmarks`
   - Thành viên B: `b/gui-mvp`, `b/informed`, `b/csp`, `b/adversarial`, `b/gui-integration`
3. **Quy ước Commit Message:** Dùng tiền tố rõ ràng: `feat:` (tính năng mới), `fix:` (sửa lỗi), `test:` (viết test), `docs:` (tài liệu/báo cáo), `refactor:` (dọn code).
4. **Cổng kiểm duyệt trước khi merge:** Chạy `pytest -v` pass 100% trên máy mình trước khi tạo Pull Request cho người còn lại review.
5. **Giữ đúng 3 mốc cứng:** Chốt Core & Interface (**Ngày 2**) → Feature Freeze (**Ngày 9**) → Code Freeze (**Ngày 11**).
6. **Không sửa `.gitignore` cho các thư mục nặng/cục bộ:** Giữ nguyên ignore cho `Information/`, `.agents/`, `.specify/`.
