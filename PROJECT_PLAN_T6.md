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
| **3 nhóm thuật toán AI** | 1. **Uninformed Search** (BFS, DFS, UCS)<br>2. **Informed Search** (Greedy, A\*)<br>3. **Complex Environment Search** (Online Re-planning, Partially Observable) | 4. **Local Search** (Hill-Climbing, Simulated Annealing, Local Beam)<br>5. **CSP** (Backtracking, Forward Checking / AC-3 / Min-Conflicts)<br>6. **Adversarial Search** (Minimax, Alpha-Beta Pruning, Expectimax) |
| **Báo cáo & Bảo vệ** | Chương 1 (Bài toán, PEAS), 3 nhóm thuật toán phụ trách, Bảng/Biểu đồ thực nghiệm | 3 nhóm thuật toán phụ trách, Kiến trúc mô phỏng, Mục Đạo đức AI (CLO2), Slide & Video demo |

---

## 2. Cấu Trúc Thư Mục & Phân Công Ai Làm Folder Nào

Để 2 người code song song không bị trùng file (tránh xung đột Git), mỗi thư mục được giao rõ người phụ trách chính:

| Thư mục / File | Người phụ trách | Nội dung thực hiện |
|---|---|---|
| `core/` | **Thành viên A** | `config.py` (hằng số), `models.py` (Robot, TrashNode, Obstacle), `environment.py` (bản đồ lưới, luật pin/rác), `interfaces.py` (interface trả về chuẩn). |
| `maps/` | **Thành viên A** | Bộ bản đồ test JSON (`map_small_10x10.json`, `20x20`, `30x30`, bản đồ khu nguy hiểm & nhiều robot). |
| `algorithms/uninformed/` | **Thành viên A** | Nhóm 1: **BFS, DFS, UCS** (`search.py`). |
| `algorithms/informed/` | **Thành viên A** | Nhóm 2: **Greedy Best-First, A\*** và hàm heuristic (`search.py`). |
| `algorithms/complex_env/` | **Thành viên A** | Nhóm 5: **Online Re-planning, Partially Observable** (`online_planner.py`). |
| `benchmarks/` | **Thành viên A** | Script chạy thực nghiệm (`run_benchmarks.py`) & lưu bảng/biểu đồ vào `benchmarks/results/`. |
| `algorithms/local_search/` | **Thành viên B** | Nhóm 3: **Hill-Climbing, Simulated Annealing, Local Beam** (`optimizer.py`). |
| `algorithms/csp/` | **Thành viên B** | Nhóm 4: **Backtracking, Forward Checking / AC-3, Min-Conflicts** (`allocator.py`). |
| `algorithms/adversarial/` | **Thành viên B** | Nhóm 6: **Minimax, Alpha-Beta Pruning, Expectimax** (`adversarial_planner.py`). |
| `ui/` | **Thành viên B** | Giao diện mô phỏng Pygame (`app.py`, `renderer.py`, `colors.py`): bản đồ, animation robot, đường đi, panel pin/rác, menu chọn kịch bản. |
| `main.py` | **Thành viên B** | Entry point khởi chạy ứng dụng mô phỏng. |
| `tests/` | **Cả 2 người** | Mỗi người tự viết unit test cho các module/thuật toán mình làm. |
| `docs/` | **Cả 2 người** | Báo cáo cuối kỳ, slide thuyết trình, sơ đồ PEAS, video demo dự phòng. |

> **Lưu ý:** File `core/interfaces.py` là chuẩn giao tiếp chung giữa 2 người — chỉ sửa khi cả hai cùng thống nhất.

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

#### Ngày 3: Uninformed Search (A) & Local Search phần 1 (B)
- **Thành viên A:**
  - [ ] Cài đặt **BFS**, **DFS** (và **UCS** có trọng số khu vực nguy hiểm) tìm đường từ robot đến điểm rác / điểm tập kết.
  - [ ] Lưu lại danh sách các ô đã duyệt (`visited_order`) để GUI có thể trực quan hóa.
- **Thành viên B:**
  - [ ] Mô hình hóa bài toán tối ưu thứ tự ghé thăm các điểm thu gom rác (hàm mục tiêu: tổng quãng đường + năng lượng tiêu thụ).
  - [ ] Cài đặt **Hill-Climbing** (kèm phép biến đổi lân cận như 2-opt / swap thứ tự điểm rác).
- **Đầu ra ngày 3:** Chạy được BFS/DFS/UCS và Hill-Climbing trên bản đồ test nhỏ.

#### Ngày 4: Informed Search (A) & Local Search phần 2 (B)
- **Thành viên A:**
  - [ ] Thiết kế hàm heuristic (Manhattan / Euclidean kết hợp trọng số chi phí khu vực nguy hiểm).
  - [ ] Cài đặt **Greedy Best-First Search** và **A\***.
  - [ ] Viết test so sánh trực tiếp BFS vs DFS vs UCS vs Greedy vs A\* trên cùng bản đồ.
- **Thành viên B:**
  - [ ] Cài đặt **Simulated Annealing** (thiết kế lịch giảm nhiệt `cooling_schedule` để thoát cực trị địa phương).
  - [ ] Cài đặt **Local Beam Search** (tùy chọn mở rộng để so sánh với Hill-Climbing và Simulated Annealing).
- **Đầu ra ngày 4:** Hoàn thành nhóm 1 (Uninformed), nhóm 2 (Informed) và nhóm 3 (Local Search).

#### Ngày 5: Quản lý Pin/Rác (A) & CSP phần 1 (B)
- **Thành viên A:**
  - [ ] Xây dựng logic vận hành đầy đủ cho robot: tự kiểm tra dung tích rác (đầy → về điểm tập kết đổ rác) và kiểm tra mức pin (yếu → về trạm sạc rồi tiếp tục).
  - [ ] Gắn A\* làm bộ tính khoảng cách/chi phí thực tế cho các module khác gọi dùng chung.
- **Thành viên B:**
  - [ ] Mô hình hóa bài toán **CSP** phân công điểm rác cho nhiều robot:
    - Biến: từng điểm rác cần thu gom.
    - Miền giá trị: danh sách các robot có thể nhận.
    - Ràng buộc: tổng khối lượng rác ≤ dung tích robot, tổng năng lượng ≤ mức pin, nằm trong phạm vi hoạt động và giới hạn thời gian.
  - [ ] Cài đặt **Backtracking Search** cơ bản.
- **Đầu ra ngày 5:** Robot biết tự quay về đổ rác/sạc pin; CSP Backtracking chạy được với 2–3 robot.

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
  - [ ] Viết cơ sở lý thuyết & cài đặt cho 3 nhóm thuật toán: Uninformed, Informed, Complex Environment.
  - [ ] Viết mục Kết quả thực nghiệm, chèn bảng/biểu đồ và phân tích ưu – nhược điểm từng thuật toán.
- **Thành viên B:**
  - [ ] Viết cơ sở lý thuyết & cài đặt cho 3 nhóm thuật toán: Local Search, CSP, Adversarial Search.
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

## 4. Quy Ước Làm Việc Nhóm (2 Người)
1. **Sync nhanh 15 phút mỗi tối:** Báo cáo 3 ý ngắn (Hôm nay xong gì – Ngày mai làm gì – Đang vướng chỗ nào).
2. **Git branch rõ ràng:** Mỗi người làm trên branch riêng (`feat/pathfinding`, `feat/csp`, `feat/gui`...), tạo Pull Request để người kia review trước khi merge vào `main`.
3. **Giữ đúng 3 mốc cứng:** Chốt Core & Interface (**Ngày 2**) → Feature Freeze (**Ngày 9**) → Code Freeze (**Ngày 11**).
