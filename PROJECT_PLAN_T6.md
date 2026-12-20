# Kế Hoạch Thực Hiện Project T6 (14 Ngày – 2 Thành Viên)

**Đề tài:** T6 – Robot tự động thu gom rác trong khu dân cư  
**Môn học:** Trí tuệ nhân tạo (ARIN230585)  
**Thời gian thực hiện:** 2 tuần (14 ngày)  
**Quy mô nhóm:** 2 thành viên (**Thành viên A** & **Thành viên B**)

---

## 1. Phân Công Trách Nhiệm Tổng Thể (Chia Đều 50/50)

Để cả 2 người đều nắm vững kiến thức cho phần **vấn đáp (Q&A)**, mỗi người phụ trách đúng **3/6 nhóm thuật toán AI** và 1 mảng kỹ thuật nền tảng:

| Hạng mục | Thành viên A | Thành viên B |
|---|---|---|
| **Hạ tầng & Sản phẩm** | Core Environment (Bản đồ, Robot, luật pin/rác, test maps) + Script Benchmark | Giao diện mô phỏng (GUI Pygame/Tkinter), animation, menu điều khiển & tích hợp |
| **3 nhóm thuật toán AI** | 1. **Uninformed Search** (BFS, DFS, UCS)<br>2. **Local Search** (Hill-Climbing, Simulated Annealing, Local Beam)<br>3. **Complex Environment Search** (Online Re-planning, Partially Observable) | 4. **Informed Search** (Greedy Best-First, A\* + heuristic)<br>5. **CSP** (Backtracking, Forward Checking / AC-3 / Min-Conflicts)<br>6. **Adversarial Search** (Minimax, Alpha-Beta Pruning, Expectimax) |
| **Báo cáo & Bảo vệ** | Chương 1 (Bài toán, PEAS), 3 nhóm thuật toán phụ trách, Bảng/Biểu đồ thực nghiệm | 3 nhóm thuật toán phụ trách, Kiến trúc mô phỏng, Mục Đạo đức AI (CLO2), Slide & Video demo |

---

## 2. Cấu Trúc Thư Mục & Phân Công Ai Làm Folder Nào

Toàn bộ source code được gom gọn trong **`waste_robot_sim/`**, còn tài liệu lý thuyết & báo cáo giữ nguyên ở gốc (`Information/`, `docs/`, `specs/`). Để 2 người code song song không bị trùng file (tránh xung đột Git), mỗi thư mục/file được giao rõ người phụ trách chính:

| Thư mục / File | Người phụ trách | Nội dung thực hiện |
|---|---|---|
| `waste_robot_sim/core/` | **Thành viên A** | `config.py`, `models.py`, `environment.py`, `interfaces.py`, `robot_controller.py`, `dynamic_sim.py`. |
| `waste_robot_sim/maps/` | **Thành viên A** | Bộ bản đồ test JSON (`map_small_10x10.json`, `map_medium_20x20.json`, `30x30`...). |
| `waste_robot_sim/algorithms/uninformed.py` | **Thành viên A** | Nhóm 1: **BFS, DFS, UCS**. |
| `waste_robot_sim/algorithms/local_search.py` | **Thành viên A** | Nhóm 3: **Hill-Climbing, Simulated Annealing, Local Beam**. |
| `waste_robot_sim/algorithms/complex_env.py` | **Thành viên A** | Nhóm 5: **Online Re-planning, Partially Observable**. |
| `waste_robot_sim/benchmarks/` | **Thành viên A** | Script chạy thực nghiệm (`run_benchmarks.py`) & lưu bảng/biểu đồ vào `results/`. |
| `waste_robot_sim/algorithms/informed.py` | **Thành viên B** | Nhóm 2: **Greedy Best-First, A\*** và hàm heuristic. |
| `waste_robot_sim/algorithms/csp.py` | **Thành viên B** | Nhóm 4: **Backtracking, Forward Checking / AC-3, Min-Conflicts**. |
| `waste_robot_sim/algorithms/adversarial.py` | **Thành viên B** | Nhóm 6: **Minimax, Alpha-Beta Pruning, Expectimax**. |
| `waste_robot_sim/ui/` | **Thành viên B** | Giao diện mô phỏng Pygame (`app.py`, `renderer.py`, `controls.py`, `colors.py`). |
| `waste_robot_sim/main.py` | **Thành viên B** | Entry point khởi chạy ứng dụng mô phỏng. |
| `waste_robot_sim/tests/` | **Cả 2 người** | Mỗi người tự viết unit test cho các module/thuật toán mình làm. |
| `docs/` & `Information/` | **Cả 2 người** | `Information/` chứa đề cương, sách & `REPORT_OUTLINE_T6.md`; `docs/` lưu báo cáo hoàn chỉnh, slide, video demo. |

> **Lưu ý:** File `waste_robot_sim/core/interfaces.py` là chuẩn giao tiếp chung giữa 2 người — chỉ sửa khi cả hai cùng thống nhất.

---

## 3. Lộ Trình Chi Tiết Từng Ngày

### TUẦN 1: XÂY DỰNG LÕI & 4 NHÓM THUẬT TOÁN NỀN

#### Ngày 1: Khởi động, Phân tích bài toán & Chốt thiết kế
- **Cùng làm:**
  - [ ] Đọc kỹ yêu cầu đề T6 và đề cương môn học; chốt công nghệ (khuyên dùng **Python 3 + Pygame + Matplotlib**).
  - [ ] Tạo Git repository (GitHub/GitLab), thống nhất cấu trúc thư mục (`core/`, `algorithms/`, `ui/`, `maps/`, `benchmarks/`).
  - [ ] Thống nhất luật mô phỏng: chi phí di chuyển, mức tiêu hao pin, dung tích thùng rác, điểm tập kết, trạm sạc, khu vực hạn chế/nguy hiểm.
  - [ ] Chốt **interface chuẩn** cho các thuật toán (input: trạng thái bản đồ, danh sách robot & điểm rác; output: lộ trình/phân công + metrics gồm `time_ms`, `nodes_expanded`, `path_cost`, `energy_used`).
- **Thành viên A:** Viết bản nháp mô tả PEAS, phân loại môi trường và đặc tả biểu diễn trạng thái.
- **Thành viên B:** Khởi tạo khung project, cài đặt thư viện (`requirements.txt`) và phác thảo bố cục màn hình GUI.
- **Đầu ra ngày 1:** Repo Git sẵn sàng + tài liệu chốt luật mô phỏng & interface.

#### Ngày 2: Xây dựng Core Environment & Khung hiển thị cơ bản
- **Thành viên A:**
  - [ ] Code lớp `GridMap`, `Robot` (vị trí, pin, dung tích rác), `TrashNode`, `DumpStation`, `ChargeStation`, `Obstacle` (tĩnh & động).
  - [ ] Tạo **4 bản đồ test chuẩn** (nhỏ `10x10`, vừa `20x20`, lớn `30x30`, bản đồ có khu vực nguy hiểm & nhiều robot) lưu dạng JSON/CSV.
- **Thành viên B:**
  - [ ] Dựng cửa sổ Pygame cơ bản đọc dữ liệu từ `GridMap` và vẽ được lưới, tường, điểm rác, điểm tập kết, trạm sạc và robot.
  - [ ] Tạo cơ chế chạy từng bước (step-by-step) và di chuyển robot theo 1 đường đi mẫu.
- **Đầu ra ngày 2:** Chạy được ứng dụng mô phỏng tối giản với 4 bản đồ chuẩn.

#### Ngày 3: Uninformed Search (A) & Informed Search phần 1 (B)
- **Thành viên A:**
  - [ ] Cài đặt **BFS**, **DFS** và **UCS** (có trọng số khu vực nguy hiểm) trong `algorithms/uninformed/search.py`.
  - [ ] Lưu lại danh sách các ô đã duyệt (`visited_order`) và viết unit test `tests/test_uninformed.py`.
- **Thành viên B:**
  - [ ] Thiết kế hàm heuristic Manhattan (admissible) và cài đặt **Greedy Best-First Search** & **A\*** trong `algorithms/informed/search.py`.
  - [ ] Viết unit test `tests/test_informed.py` kiểm chứng `A*` ra đúng chi phí tối ưu bằng `UCS` nhưng mở rộng ít ô hơn.
- **Đầu ra ngày 3:** Cả 2 người cùng hoàn thành phần tìm đường (5 thuật toán BFS, DFS, UCS, Greedy, A\*) ngay từ đầu tuần 1.

#### Ngày 4: Local Search (A) & Gắn 5 Thuật Toán Lên GUI (B)
- **Thành viên A:**
  - [ ] Mô hình hóa bài toán tối ưu thứ tự ghé thăm các điểm thu gom rác (tổng quãng đường + năng lượng tiêu thụ).
  - [ ] Cài đặt **Hill-Climbing**, **Simulated Annealing** (và **Local Beam Search** mở rộng) trong `algorithms/local_search/optimizer.py`.
- **Thành viên B:**
  - [ ] Nối 5 thuật toán (BFS, DFS, UCS, Greedy, A\*) vào `ui/app.py` và `ui/renderer.py` (phím/nút `1`–`5`, hiển thị sóng duyệt, đường đi, bảng metrics, đổi bản đồ `M`).
  - [ ] Chạy thử so sánh trực quan BFS vs DFS vs UCS vs Greedy vs A\* trên cùng bản đồ `10x10` và `20x20`.
- **Đầu ra ngày 4:** Hoàn thành nhóm 1 (Uninformed), nhóm 2 (Informed), nhóm 3 (Local Search) và bản demo GUI tìm đường hoàn chỉnh.

#### Ngày 5: Quản lý Pin/Rác & Test Local Search (A) & CSP phần 1 (B)
- **Thành viên A:**
  - [ ] Xây dựng logic vận hành đầy đủ cho robot: tự kiểm tra dung tích rác (đầy → về điểm tập kết đổ rác) và kiểm tra mức pin (yếu → về trạm sạc rồi tiếp tục).
  - [ ] Gắn A\* (do B viết) làm bộ tính khoảng cách/chi phí thực tế cho Local Search và viết unit test `tests/test_local_search.py`.
- **Thành viên B:**
  - [ ] Mô hình hóa bài toán **CSP** phân công điểm rác cho nhiều robot:
    - Biến: từng điểm rác cần thu gom.
    - Miền giá trị: danh sách các robot có thể nhận.
    - Ràng buộc: tổng khối lượng rác ≤ dung tích robot, tổng năng lượng ≤ mức pin, nằm trong phạm vi hoạt động và giới hạn thời gian.
  - [ ] Cài đặt **Backtracking Search** cơ bản trong `algorithms/csp/allocator.py`.
- **Đầu ra ngày 5:** Robot biết tự quay về đổ rác/sạc pin; Local Search chạy qua test; CSP Backtracking chạy được với 2–3 robot.

#### Ngày 6: Kiểm thử chéo Tuần 1 (A) & CSP phần 2 (B)
- **Thành viên A:**
  - [ ] Viết bộ unit test kiểm tra 3 nhóm thuật toán đầu tiên trên cả 4 bản đồ.
  - [ ] Chuẩn bị mô phỏng vật cản động (người đi bộ, phương tiện di chuyển ngẫu nhiên/theo tuyến, đường bị chặn tạm thời) cho tuần 2.
- **Thành viên B:**
  - [ ] Nâng cấp CSP với **Forward Checking** và **Arc Consistency (AC-3)** (hoặc **Min-Conflicts**) để tăng tốc độ phân công khi số điểm rác lớn.
  - [ ] So sánh số lần quay lui (backtracks) và thời gian chạy giữa Backtracking thường và có Forward Checking/AC-3.
- **Cùng làm (Cuối ngày 6 – Milestone Tuần 1):**
  - [ ] Merge code vào nhánh chính (`main`), đảm bảo 4/6 nhóm thuật toán chạy ổn định.

---

### TUẦN 2: MÔI TRƯỜNG PHỨC TẠP, ĐỐI KHÁNG, THỰC NGHIỆM & BÁO CÁO

#### Ngày 7: Complex Environment Search (A) & Adversarial Search phần 1 (B)
- **Thành viên A:**
  - [ ] Cài đặt cơ chế **Partially Observable** (robot chỉ nhìn thấy trong bán kính cảm biến `R`, cập nhật bản đồ nội bộ dần khi di chuyển).
  - [ ] Cài đặt **Online Search / Dynamic Re-planning**: khi cảm biến phát hiện người đi bộ, xe cộ hoặc đường bị chặn nằm trên lộ trình cũ, robot tự lập lại đường đi an toàn.
- **Thành viên B:**
  - [ ] Thiết kế kịch bản **Adversarial Search**: robot di chuyển trong khu vực có tác nhân gây cản trở (phương tiện/người di chuyển khó dự đoán).
  - [ ] Xây dựng hàm đánh giá trạng thái (evaluation function: khoảng cách đến mục tiêu, khoảng cách an toàn tới tác nhân cản trở, phạt va chạm/ngõ cụt).
  - [ ] Cài đặt **Minimax** và **Alpha-Beta Pruning** (kịch bản đối thủ cản trở xấu nhất).
- **Đầu ra ngày 7:** Chạy được Re-planning trên bản đồ động và Alpha-Beta trên kịch bản tránh vật cản.

#### Ngày 8: Hoàn thiện Complex Search (A) & Adversarial Search phần 2 (B)
- **Thành viên A:**
  - [ ] Bổ sung xử lý tình huống môi trường chưa biết hoàn toàn / đường cụt bất ngờ (hoặc AND-OR Search cho các hành động có kết quả không chắc chắn).
  - [ ] Kiểm thử tỷ lệ hoàn thành nhiệm vụ và số lần tránh va chạm khi mật độ vật cản động tăng dần.
- **Thành viên B:**
  - [ ] Cài đặt **Expectimax** (mô hình hóa tác nhân cản trở di chuyển theo xác suất, sát thực tế hơn Minimax).
  - [ ] So sánh hành vi và độ an toàn giữa Alpha-Beta Pruning và Expectimax.
- **Đầu ra ngày 8:** Hoàn thành đủ **6/6 nhóm thuật toán** theo đúng yêu cầu đề T6.

#### Ngày 9: Tích hợp toàn hệ thống & Hoàn thiện GUI (Feature Freeze)
- **Thành viên A:**
  - [ ] Chuẩn hóa toàn bộ pipeline kết hợp (VD: CSP phân công → Local Search sắp xếp thứ tự → A\*/Online Search dẫn đường → Adversarial xử lý khi gặp tác nhân cản trở gần).
  - [ ] Hỗ trợ xử lý kết nối giữa các thuật toán và lớp `Environment`.
- **Thành viên B:**
  - [ ] Hoàn thiện giao diện điều khiển: menu chọn bản đồ, chọn thuật toán / chế độ demo cho từng nhóm trong 6 nhóm, thanh chỉnh tốc độ, nút Start/Pause/Reset.
  - [ ] Hiển thị trực quan panel thông số thời gian thực: mức pin, lượng rác hiện tại/tối đa, tổng quãng đường, số node mở rộng, trạng thái robot.
- **Cùng làm (Cuối ngày 9 – Feature Freeze):**
  - [ ] Chạy thử toàn bộ 6 chế độ demo trên 1 giao diện thống nhất.

#### Ngày 10: Chạy Thực nghiệm, Benchmark & Vẽ biểu đồ
- **Thành viên A:**
  - [ ] Viết script benchmark chạy tự động trên nhiều kích thước bản đồ và mức độ phức tạp (tĩnh/động, ít/nhiều robot).
  - [ ] Thu thập bảng số liệu chuẩn (thời gian chạy, số node duyệt, độ dài đường đi, năng lượng tiêu thụ, số lần va chạm/hoàn thành).
  - [ ] Xuất biểu đồ so sánh bằng `matplotlib` (lưu ảnh PNG chất lượng cao cho báo cáo & slide).
- **Thành viên B:**
  - [ ] Kiểm thử giao diện trên các kịch bản edge-case: nhiều robot cùng đi vào ngõ hẹp (deadlock), điểm rác bị bao vây, robot hết pin giữa đường, rác vượt tải trọng.
  - [ ] Ghi nhận danh sách bug và bắt đầu fix các lỗi hiển thị/logic.
- **Đầu ra ngày 10:** Bộ số liệu + biểu đồ thực nghiệm hoàn chỉnh.

#### Ngày 11: Fix Bug Triệt Để & Đóng Gói Source Code (Code Freeze)
- **Thành viên A:**
  - [ ] Fix toàn bộ bug thuật toán và edge-case phát hiện ở ngày 10.
  - [ ] Dọn dẹp code, thêm comment giải thích rõ các hàm thuật toán chính.
- **Thành viên B:**
  - [ ] Fix toàn bộ bug GUI, hoàn thiện trải nghiệm người dùng khi demo.
  - [ ] Viết file `README.md` chi tiết (cách cài môi trường, lệnh chạy app, lệnh chạy benchmark, cấu trúc thư mục).
- **Cùng làm (Cuối ngày 11 – Code Freeze):**
  - [ ] Đóng băng code, không thêm tính năng mới để tránh phát sinh lỗi sát ngày nộp.

#### Ngày 12: Viết Báo Cáo Cuối Kỳ (Bản hoàn chỉnh)
- **Thành viên A:**
  - [ ] Viết Chương 1: Giới thiệu đề tài, mô hình hóa bài toán (PEAS, loại môi trường, không gian trạng thái).
  - [ ] Viết cơ sở lý thuyết & cài đặt cho 3 nhóm thuật toán: Uninformed, Local Search, Complex Environment.
  - [ ] Viết mục Kết quả thực nghiệm, chèn bảng/biểu đồ và phân tích ưu – nhược điểm từng thuật toán.
- **Thành viên B:**
  - [ ] Viết cơ sở lý thuyết & cài đặt cho 3 nhóm thuật toán: Informed Search, CSP, Adversarial Search.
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

| File | Chữ ký hàm cố định | Kiểu trả về |
|---|---|---|
| `waste_robot_sim/algorithms/uninformed.py` | `bfs(env, start, goal)`, `dfs(env, start, goal)`, `ucs(env, start, goal)` | `SearchResult` |
| `waste_robot_sim/algorithms/informed.py` | `manhattan_heuristic(a, b)` → `float`; `greedy_best_first(env, start, goal)`, `a_star(env, start, goal)` | `SearchResult` |
| `waste_robot_sim/algorithms/local_search.py` | `hill_climbing(env, robot_id, trash_ids)`, `simulated_annealing(...)`, `local_beam_search(..., beam_width=3)` | `OptimizationResult` |
| `waste_robot_sim/algorithms/csp.py` | `allocate_backtracking(env)`, `allocate_forward_checking(env)`, `allocate_min_conflicts(env, max_steps=1000)` | `AllocationResult` |
| `waste_robot_sim/algorithms/complex_env.py` | `online_replan_step(env, robot_id, goal)` | `SearchResult` |
| `waste_robot_sim/algorithms/adversarial.py` | `choose_move_alpha_beta(env, robot_id, goal, depth=3)`, `choose_move_expectimax(env, robot_id, goal, depth=3)` | `Position` |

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
