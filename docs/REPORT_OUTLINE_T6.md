# KHUNG BÁO CÁO ĐỒ ÁN CUỐI KỲ – MÔN TRÍ TUỆ NHÂN TẠO (ARIN230585)

> **Hướng dẫn sử dụng file này:** Đây là khung sườn chuẩn bám sát đề tài **T6** (`FINAL TOPICS.pdf`) và đề cương môn học (`ARIN230585_ArtificialIntelligence_EN.pdf`). Các mục có gắn nhãn `[Thành viên A]` / `[Thành viên B]` khớp với bảng phân công trong `PROJECT_PLAN_T6.md`. Khi làm xong phần code & benchmark, 2 bạn chỉ cần điền nội dung, ảnh chụp màn hình và số liệu thực nghiệm vào từng mục rồi xuất sang Word/PDF.

---

## TRANG BÌA (MẪU)

- **TRƯỜNG ĐẠI HỌC SƯ PHẠM KỸ THUẬT TP. HỒ CHÍ MINH (HCMUTE)**
- **KHOA CÔNG NGHỆ THÔNG TIN**
- **BÁO CÁO ĐỒ ÁN CUỐI KỲ**
- **Môn học:** Trí tuệ nhân tạo (*Introduction to Artificial Intelligence* – `ARIN230585`)
- **Đề tài (T6):** Robot tự động thu gom rác trong khu dân cư (*Autonomous Waste Collection Robot in Residential Areas*)
- **Giảng viên hướng dẫn:** TS. Phan Thị Huyền Trang *(hoặc PGS.TS. Hoàng Văn Dũng)*
- **Sinh viên thực hiện:**
  1. `[Họ và tên Thành viên A]` – MSSV: `[...]` – Tỷ lệ đóng góp: `50%`
  2. `[Họ và tên Thành viên B]` – MSSV: `[...]` – Tỷ lệ đóng góp: `50%`
- **TP. Hồ Chí Minh, tháng ... năm 2026**

---

## LỜI CAM ĐOAN & ĐẠO ĐỨC NGHIÊN CỨU
*(Theo quy định mục 13 trong đề cương `ARIN230585`)*
- Cam kết sản phẩm và báo cáo do nhóm tự thực hiện, mọi tài liệu tham khảo đều được trích dẫn đầy đủ, không sao chép/đạo văn.

## MỤC LỤC / DANH MỤC HÌNH ẢNH / DANH MỤC BẢNG BIỂU
*(Tự động sinh khi chuyển sang Word/LaTeX)*

---

## CHƯƠNG 1: TỔNG QUAN & MÔ HÌNH HÓA BÀI TOÁN `[Thành viên A]`

### 1.1. Đặt vấn đề & Lý do chọn đề tài
- Bối cảnh thu gom rác trong khu dân cư hiện đại (nhiều tuyến đường hẹp, có người đi bộ, phương tiện, khu vực nguy hiểm).
- Nhu cầu tự động hóa robot thu gom giúp tối ưu quãng đường, năng lượng pin và đảm bảo an toàn.

### 1.2. Mục tiêu & Phạm vi đồ án
- Mục tiêu: Xây dựng hệ thống mô phỏng robot thu gom rác trên bản đồ khu dân cư 2D, ứng dụng và so sánh đủ **6 nhóm thuật toán AI** trong chương trình học.
- Phạm vi: Bản đồ lưới rời rạc (`10x10`, `20x20`, `30x30`), di chuyển 4 hướng, có quản lý pin, dung tích rác, điểm tập kết, trạm sạc và vật cản tĩnh/động.

### 1.3. Mô hình hóa tác tử thông minh (PEAS)
| Thành phần | Mô tả trong bài toán T6 |
|---|---|
| **P**erformance measure | Tổng quãng đường ngắn nhất, tổng chi phí an toàn thấp nhất, năng lượng pin tiêu thụ ít, tỷ lệ gom hết rác cao, 0 va chạm. |
| **E**nvironment | Bản đồ khu dân cư gồm đường đi, nhà/tường, khu nguy hiểm, điểm rác, điểm tập kết, trạm sạc, người đi bộ và phương tiện di chuyển. |
| **A**ctuators | Hệ thống di chuyển 4 hướng (Lên/Xuống/Trái/Phải), cơ cấu gắp/thu gom rác, đổ rác tại điểm tập kết, nạp pin tại trạm sạc. |
| **S**ensors | Cảm biến định vị vị trí `(row, col)`, cảm biến phát hiện vật cản trong bán kính `sensor_radius`, cảm biến mức pin và tải trọng thùng rác. |

### 1.4. Phân loại môi trường
- **Quan sát (Observability):** Quan sát đầy đủ (ở kịch bản tĩnh) / Quan sát một phần – *Partially Observable* (ở kịch bản Complex Environment).
- **Tính tất định (Determinism):** Tất định (môi trường tĩnh) / Ngẫu nhiên – *Stochastic* (khi có người đi bộ, xe cộ di chuyển khó dự đoán).
- **Tính động (Dynamics):** Tĩnh (tìm đường cơ bản) / Động – *Dynamic* (môi trường thay đổi khi robot đang di chuyển).
- **Số tác nhân:** Đơn tác nhân → Đa tác nhân (*Multi-agent*, hợp tác qua CSP và đối kháng/cản trở qua Adversarial Search).
- **Không gian & Thời gian:** Rời rạc (*Discrete*).

### 1.5. Biểu diễn bài toán tìm kiếm
- **Trạng thái (State):** Vị trí robot `(row, col)`, mức pin, lượng rác đang mang, trạng thái các điểm rác và vật cản.
- **Trạng thái đầu (Initial State)** & **Kiểm tra đích (Goal Test)**.
- **Hành động (Actions):** 4 hướng chuẩn `DIRECTIONS_4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]`.
- **Hàm chi phí bước đi (Step Cost):** Đường thường = `1.0`, khu vực hạn chế/nguy hiểm = `5.0`.

---

## CHƯƠNG 2: CƠ SỞ LÝ THUYẾT & THIẾT KẾ 6 NHÓM THUẬT TOÁN AI

> *Gợi ý trình bày đồng nhất cho cả 6 mục bên dưới: (a) Lý thuyết ngắn gọn, (b) Cách ánh xạ vào bài toán T6, (c) Cấu trúc dữ liệu / Công thức / Ràng buộc, (d) Độ phức tạp thời gian & không gian.*

### 2.1. Nhóm 1 – Uninformed Search (`BFS` `[A]` & `DFS` `[B]`)
- **BFS `[A]`:** Dùng hàng đợi FIFO (`deque`), tìm đường ít bước nhất (không xét trọng số nguy hiểm).
- **DFS `[B]`:** Dùng stack lặp (`list`) + tập `visited` tránh lặp vô hạn.
- **Độ phức tạp & So sánh lý thuyết:** Bảng so sánh Completeness, Optimality, Time, Space giữa BFS và DFS.

### 2.2. Nhóm 2 – Informed Search (`Greedy Best-First` `[A]` & `A*` `[B]`)
- **Thiết kế hàm heuristic `[B]`:** Khoảng cách Manhattan $h(n) = (|r_n - r_{\text{goal}}| + |c_n - c_{\text{goal}}|) \times 1.0$.
- **Chứng minh tính chấp nhận được (*Admissible*) & nhất quán (*Consistent*):** Vì robot chỉ đi 4 hướng và mọi bước đi đều có chi phí $\ge 1.0$, nên $h(n) \le h^*(n)$ → **A\* đảm bảo tìm ra đường đi có tổng chi phí tối ưu**.
- **Greedy Best-First Search `[A]` ($f(n) = h(n)$)** vs **A\* `[B]` ($f(n) = g(n) + h(n)$)**.

### 2.3. Nhóm 3 – Local Search (`Hill-Climbing` `[A]` & `Simulated Annealing` `[B]`)
- **Bài toán áp dụng:** Tối ưu thứ tự ghé thăm các điểm thu gom rác (dạng TSP/VRP) để giảm tổng quãng đường và năng lượng pin.
- **Hàm mục tiêu & Phép sinh lân cận:** Hoán đổi (`swap`) / đảo đoạn (`2-opt`), tính chi phí thực tế bằng A\*.
- **Hill-Climbing `[A]`:** Nhanh nhưng dễ kẹt ở cực trị địa phương (*local optima*).
- **Simulated Annealing `[B]`:** Cơ chế chấp nhận trạng thái xấu hơn với xác suất $e^{-\Delta E / T}$ và lịch giảm nhiệt (*cooling schedule*) để thoát cực trị địa phương.

### 2.4. Nhóm 4 – Constraint Satisfaction Problems (`Backtracking` `[A]` & `Forward Checking` `[B]`)
- **Mô hình hóa CSP phân công đa robot:**
  - Biến (*Variables*): Tập các điểm rác $T_1, T_2, \dots, T_n$.
  - Miền giá trị (*Domains*): Tập các robot $\{R_1, R_2, \dots, R_m\}$.
  - Ràng buộc (*Constraints*): Dung tích chứa rác tối đa, mức pin khả dụng, phạm vi hoạt động và thời gian thực hiện.
- **Backtracking `[A]`** vs **Forward Checking `[B]`** (cắt tỉa miền giá trị sớm để giảm số lần quay lui).

### 2.5. Nhóm 5 – Complex Environment Search (`Online Re-planning` `[A]` & `Partially Observable` `[B]`)
- **Online Re-planning `[A]`:** Lập lại lộ trình trực tuyến bằng A\* khi xuất hiện người đi bộ, phương tiện hoặc đường bị chặn đột xuất nằm trên đường cũ.
- **Partially Observable `[B]`:** Robot chỉ quan sát trong bán kính cảm biến `sensor_radius`, cập nhật dần bản đồ nội bộ khi di chuyển.

### 2.6. Nhóm 6 – Adversarial Search (`Alpha-Beta Pruning` `[A]` & `Expectimax` `[B]`)
- **Bối cảnh áp dụng:** Robot di chuyển tại khu vực có tác nhân gây cản trở (phương tiện/người di chuyển khó dự đoán).
- **Hàm đánh giá trạng thái (*Evaluation Function*):** Kết hợp khoảng cách đến đích, khoảng cách an toàn đến vật cản động, phạt nặng khi va chạm hoặc vào ngõ cụt.
- **Minimax + Alpha-Beta Pruning `[A]`** (kịch bản cản trở xấu nhất – *worst-case*) vs **Expectimax `[B]`** (tác nhân di chuyển theo xác suất ngẫu nhiên – sát thực tế khu dân cư hơn).

---

## CHƯƠNG 3: THIẾT KẾ & XÂY DỰNG HỆ THỐNG MÔ PHỎNG `[Thành viên B]`

### 3.1. Kiến trúc tổng thể hệ thống
- Sơ đồ khối kiến trúc 4 tầng trong `waste_robot_sim/`: `core/` (mô hình & luật môi trường) → `algorithms/` (6 nhóm thuật toán) → `ui/` (Pygame trực quan hóa) → `benchmarks/` & `tests/`.
- Chèn sơ đồ kiến trúc (Mermaid/Draw.io) và giải thích luồng phối hợp giữa các module.

### 3.2. Thiết kế dữ liệu & Bản đồ khu dân cư
- Cấu trúc file JSON trong `waste_robot_sim/maps/` (`map_small_10x10.json`, `map_medium_20x20.json`, `map_large_30x30.json`).
- Hợp đồng dữ liệu dùng chung (`SearchResult`, `OptimizationResult`, `AllocationResult`).

### 3.3. Sản phẩm mô phỏng trực quan (Pygame)
- Chèn ảnh chụp màn hình giao diện:
  - *Hình 3.1:* Giao diện bản đồ khu dân cư & bảng thông số HUD (pin, rác, metrics).
  - *Hình 3.2:* Trực quan hóa sóng duyệt và đường đi của BFS vs A\* trên cùng bản đồ.
  - *Hình 3.3:* Mô phỏng nhiều robot + vật cản động + lập lại lộ trình trực tuyến.
- Mô tả các thao tác điều khiển (nút bấm & phím tắt).

---

## CHƯƠNG 4: THỰC NGHIỆM, SO SÁNH & ĐÁNH GIÁ KẾT QUẢ `[Thành viên A]`

### 4.1. Môi trường & Kịch bản thực nghiệm
- Cấu hình máy chạy thử, phiên bản Python & thư viện.
- Bộ bản đồ chuẩn: Nhỏ (`10x10`), Vừa (`20x20`), Lớn (`30x30`), kịch bản tĩnh & động.

### 4.2. So sánh Uninformed Search vs Informed Search
*(Điền số liệu xuất từ `benchmarks/run_benchmarks.py`)*

| Bản đồ | Thuật toán | Tìm thấy? | Số bước | Tổng chi phí | Số node mở rộng | Thời gian (ms) |
|---|---|---:|---:|---:|---:|---:|
| `10x10` | BFS | ... | ... | ... | ... | ... |
| `10x10` | DFS | ... | ... | ... | ... | ... |
| `10x10` | Greedy | ... | ... | ... | ... | ... |
| `10x10` | A\* | ... | ... | ... | ... | ... |
| `20x20` | BFS / DFS / Greedy / A\* | ... | ... | ... | ... | ... |

- *Chèn biểu đồ cột so sánh `Nodes Expanded`, `Path Cost` và `Runtime (ms)` từ `benchmarks/results/`.*
- **Phân tích:** Vì sao BFS ít bước nhưng chi phí cao khi cắt qua khu nguy hiểm; vì sao A\* đạt tổng chi phí thấp nhất đồng thời giảm mạnh số node mở rộng so với BFS.

### 4.3. So sánh Local Search (Tối ưu thứ tự thu gom)
| Thuật toán | Tổng chi phí ban đầu | Tổng chi phí sau tối ưu | Mức giảm (%) | Số vòng lặp | Thời gian (ms) |
|---|---:|---:|---:|---:|---:|
| Hill-Climbing | ... | ... | ... | ... | ... |
| Simulated Annealing | ... | ... | ... | ... | ... |

### 4.4. So sánh CSP (Phân công đa robot)
| Thuật toán | Số điểm rác / Số robot | Hợp lệ? | Số lần quay lui (Backtracks) | Thời gian (ms) |
|---|---|---|---:|---:|
| Backtracking | ... | ... | ... | ... |
| Forward Checking | ... | ... | ... | ... |

### 4.5. Đánh giá Complex Environment & Adversarial Search
| Kịch bản / Thuật toán | Tỷ lệ hoàn thành (%) | Số lần lập lại lộ trình | Số lần va chạm | Tổng quãng đường |
|---|---:|---:|---:|---:|
| Online Re-planning (Partially Observable) | ... | ... | ... | ... |
| Alpha-Beta Pruning | ... | ... | ... | ... |
| Expectimax | ... | ... | ... | ... |

### 4.6. Tổng hợp ưu – nhược điểm các thuật toán
- Tóm tắt điều kiện áp dụng tốt nhất của từng nhóm thuật toán trong hệ thống robot thực tế.

---

## CHƯƠNG 5: ĐẠO ĐỨC, AN TOÀN AI & KHÍA CẠNH PHÁP LÝ (CLO2) `[Thành viên B]`

> *Mục bắt buộc để đạt chuẩn đầu ra **CLO2** theo đề cương `ARIN230585`.*

### 5.1. An toàn vật lý trong khu dân cư
- Ưu tiên tuyệt đối tránh va chạm với người đi bộ, trẻ em, người cao tuổi và vật nuôi (tích hợp chi phí phạt cao cho khu vực nguy hiểm & thuật toán né tránh an toàn).
- Cơ chế dừng khẩn cấp (*fail-safe*) khi bị bao vây hoặc mất tín hiệu cảm biến.

### 5.2. Quyền riêng tư & Bảo vệ dữ liệu
- Robot hoạt động trong khu dân cư sử dụng camera/cảm biến có nguy cơ ghi lại hình ảnh riêng tư của cư dân.
- Giải pháp đề xuất: Xử lý dữ liệu cảm biến cục bộ (*on-device*), ẩn danh khuôn mặt/biển số xe, không lưu trữ dữ liệu hình ảnh không cần thiết.

### 5.3. Trách nhiệm pháp lý & Minh bạch thuật toán
- Phân định trách nhiệm giữa nhà sản xuất, đơn vị vận hành khu dân cư và người sử dụng khi xảy ra sự cố va chạm.
- Ghi nhật ký quyết định (*decision logging*) để có thể giải thích vì sao robot chọn lộ trình đó.

---

## CHƯƠNG 6: KẾT LUẬN & HƯỚNG PHÁT TRIỂN `[Cả 2 người]`

### 6.1. Kết quả đạt được
- Hoàn thành đủ 6 nhóm thuật toán AI, sản phẩm mô phỏng trực quan Pygame, bộ kiểm thử tự động `pytest` và benchmark định lượng.

### 6.2. Hạn chế hiện tại
- Bản đồ mô phỏng ở dạng lưới rời rạc 2D, chưa mô phỏng động học bánh xe thực tế và thời tiết ngoài trời.

### 6.3. Hướng phát triển tương lai
- Tích hợp mô phỏng vật lý 3D (ROS / Gazebo), nhận diện & phân loại rác bằng Computer Vision, và ứng dụng Reinforcement Learning cho điều phối đa robot quy mô lớn.

---

## TÀI LIỆU THAM KHẢO
1. Russell, S. J., & Norvig, P. (2016/2020). *Artificial Intelligence: A Modern Approach* (3rd/4th ed.). Pearson.
2. Lapan, M. (2020). *Deep Reinforcement Learning Hands-On*. Packt Publishing Ltd.
3. Tài liệu đề cương môn học *Introduction to Artificial Intelligence (ARIN230585)*, Khoa CNTT, Trường ĐH Sư phạm Kỹ thuật TP.HCM.
4. *(Bổ sung thêm các bài báo/tài liệu tham khảo nhóm đọc thêm theo chuẩn IEEE hoặc APA.)*

---

## PHỤ LỤC: BẢNG PHÂN CÔNG & ĐÁNH GIÁ ĐÓNG GÓP THÀNH VIÊN

| STT | Họ và tên | MSSV | Công việc đảm nhận | Mức độ hoàn thành | Tỷ lệ đóng góp |
|---|---|---|---|---:|---:|
| 1 | `Tuấn (Thành viên A)` | `[...]` | `core/`, `maps/`, `benchmarks/`, 6 thuật toán (BFS, Greedy, Hill-Climbing, Backtracking, Online Re-planning, Alpha-Beta), Báo cáo (Ch. 1, phần A Ch. 2, Ch. 4) | 100% | 50% |
| 2 | `Duy (Thành viên B)` | `[...]` | `ui/`, `main.py`, 6 thuật toán (DFS, A\*, Simulated Annealing, Forward Checking, Partially Observable, Expectimax), Slide & Video, Báo cáo (phần B Ch. 2, Ch. 3, Ch. 5) | 100% | 50% |
