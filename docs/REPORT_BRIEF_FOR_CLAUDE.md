# ĐẶC TẢ & DỮ LIỆU BÁO CÁO ĐỒ ÁN CUỐI KỲ (ĐỂ TẠO FORM WORD / PDF)

> **Gợi ý prompt khi gửi file này lên Claude:**  
> *"Dựa trên toàn bộ cấu trúc, yêu cầu định dạng và dữ liệu thực tế trong file đính kèm, hãy tạo cho tôi một file báo cáo đồ án cuối kỳ chuẩn học thuật (định dạng `.docx` / Word, font Times New Roman 13pt, trình bày sạch đẹp, có trang bìa khung viền chuẩn ĐH Sư phạm Kỹ thuật TP.HCM, mục lục, bảng biểu đóng khung, hộp mã giả thuật toán, công thức toán học). **QUY TẮC QUAN TRỌNG:** (1) Với tất cả các mục của **Tuấn (`[Tuấn]`)**, hãy viết đầy đủ, phân tích sâu, rõ ràng từng thuật toán kèm mã giả và giải thích cài đặt; (2) Với tất cả các mục đánh dấu **`[PHẦN DUY ĐIỀN]`**, **KHÔNG viết nội dung hộ** — chỉ tạo đúng tiêu đề mục và 1 khung hộp trống nổi bật ghi `[PHẦN CỦA THÀNH VIÊN B (DUY) – TỰ ĐIỀN NỘI DUNG TẠI ĐÂY]` để Duy mở file Word tự điền sau."*

---

## 1. YÊU CẦU ĐỊNH DẠNG FORM BÁO CÁO (CHUẨN HCMUTE)

- **Khổ giấy:** A4 (210 × 297 mm), dọc (Portrait).
- **Canh lề:** Trái `3.0 cm`, Phải `2.0 cm`, Trên `2.5 cm`, Dưới `2.5 cm`.
- **Font chữ:** `Times New Roman` (tiếng Việt có dấu chuẩn Unicode).
  - Tiêu đề Chương: **16pt, IN HOA, ĐẬM**, căn giữa, ngắt trang mới trước mỗi chương.
  - Mục cấp 2 (`1.1`, `2.1`...): **14pt, ĐẬM**.
  - Mục cấp 3 (`1.1.1`...): **13pt, ĐẬM, NGHIÊNG**.
  - Nội dung chính: **13pt**, giãn dòng `1.3` – `1.5`, căn đều 2 bên (Justify), thụt đầu dòng đoạn văn `1.0 cm`.
  - Bảng biểu & chú thích hình: **11–12pt** (tên bảng đặt **phía trên** bảng; tên hình đặt **phía dưới** hình).
  - Hộp mã giả / code snippet: font `Consolas` hoặc `Courier New` **10.5pt**, nền xám nhạt có viền mỏng.
- **Số trang:** Phần đầu (Lời cảm ơn, Cam đoan, Mục lục, Danh mục hình/bảng) đánh số La Mã (`i, ii, iii...`); từ Chương 1 trở đi đánh số Ả Rập (`1, 2, 3...`) ở giữa chân trang.

---

## 2. THÔNG TIN TRANG BÌA & THÀNH VIÊN

- **Trường:** TRƯỜNG ĐẠI HỌC SƯ PHẠM KỸ THUẬT TP. HỒ CHÍ MINH (HCMUTE)
- **Khoa:** KHOA CÔNG NGHỆ THÔNG TIN
- **Loại tài liệu:** BÁO CÁO ĐỒ ÁN CUỐI KỲ
- **Môn học:** Trí tuệ nhân tạo (*Introduction to Artificial Intelligence*) – Mã môn: `ARIN230585`
- **Đề tài (T6):** **Robot tự động thu gom rác trong khu dân cư**  
  *(Autonomous Waste Collection Robot in Residential Areas)*
- **Giảng viên hướng dẫn:** TS. Phan Thị Huyền Trang *(hoặc PGS.TS. Hoàng Văn Dũng – chừa chỗ chỉnh)*
- **Nhóm thực hiện (2 thành viên – đóng góp 50/50):**
  1. **Huỳnh Lê Anh Tuấn** (Thành viên A) – MSSV: `[Điền MSSV Tuấn]` – Tỷ lệ đóng góp: `50%`
  2. **Duy** (Thành viên B) – MSSV: `[Điền MSSV Duy]` – Tỷ lệ đóng góp: `50%`
- **Địa điểm & Thời gian:** TP. Hồ Chí Minh, tháng 12 năm 2026

---

## 3. CẤU TRÚC CHI TIẾT 6 CHƯƠNG & NỘI DUNG CẦN TRÌNH BÀY

### PHẦN MỞ ĐẦU
1. **Trang bìa chính** (có khung viền đôi chuẩn đồ án) + **Trang bìa phụ**.
2. **Lời cam đoan & Đạo đức nghiên cứu:** Cam kết đồ án tự thực hiện, trích dẫn đầy đủ, không đạo văn theo Quyết định 1047/QĐ-ĐHSPKT (mục 13 đề cương `ARIN230585`).
3. **Bảng phân công công việc nhóm** (tóm tắt 50/50: mỗi người phụ trách đúng 1 thuật toán trong mỗi nhóm của 6 nhóm AI + mảng hạ tầng riêng).
4. **Mục lục**, **Danh mục hình ảnh**, **Danh mục bảng biểu**.

---

### CHƯƠNG 1: TỔNG QUAN & MÔ HÌNH HÓA BÀI TOÁN `[Phụ trách: Tuấn]`

#### 1.1. Đặt vấn đề & Lý do chọn đề tài
- Trong khu dân cư đô thị, việc thu gom rác tại nhiều điểm rải rác gặp các bài toán thực tế: đường hẹp nhiều ngã rẽ, khu vực nguy hiểm/hạn chế, người đi bộ và phương tiện di chuyển bất ngờ, giới hạn dung tích thùng rác và năng lượng pin của robot.
- Mục tiêu đồ án: Xây dựng hệ thống mô phỏng **Robot tự động thu gom rác trong khu dân cư** trên bản đồ lưới 2D, ứng dụng và so sánh thực nghiệm đủ **6 nhóm thuật toán AI** (12 thuật toán) theo giáo trình *Russell & Norvig (2020)*.

#### 1.2. Mô tả tác tử thông minh theo mô hình PEAS (trình bày dạng bảng)
- **P (Performance measure):** Tổng quãng đường ngắn nhất, tổng chi phí an toàn thấp nhất (tránh khu nguy hiểm), tiết kiệm pin, thu gom hết rác, 0 va chạm với vật cản động.
- **E (Environment):** Bản đồ lưới khu dân cư (`10x10`, `20x20`, `30x30`) gồm đường đi (`0`), nhà/tường (`1`), khu vực nguy hiểm (`2`), điểm tập kết rác (`3`), trạm sạc pin (`4`), điểm rác, người đi bộ và phương tiện di chuyển.
- **A (Actuators):** Di chuyển 4 hướng chuẩn (Lên, Xuống, Trái, Phải), thu gom rác tại điểm rác, đổ rác tại điểm tập kết, sạc pin tại trạm sạc.
- **S (Sensors):** Cảm biến tọa độ `(row, col)`, cảm biến phát hiện vật cản trong bán kính `sensor_radius`, cảm biến mức pin (`battery`) và tải trọng thùng rác (`current_load`).

#### 1.3. Phân loại môi trường (trình bày dạng bảng)
- Quan sát đầy đủ (*Fully Observable* ở kịch bản tĩnh) / Quan sát một phần (*Partially Observable* ở Nhóm 5).
- Tất định (*Deterministic* ở kịch bản tĩnh) / Ngẫu nhiên (*Stochastic* khi có người đi bộ, xe cộ).
- Tĩnh (*Static*) → Động (*Dynamic*).
- Đơn tác nhân → Đa tác nhân (*Multi-agent*, hợp tác qua CSP và đối kháng qua Adversarial Search).
- Rời rạc (*Discrete* về không gian lưới và bước thời gian).

#### 1.4. Biểu diễn bài toán tìm kiếm & Luật vận hành
- **Hệ tọa độ:** `(row, col)` (gốc `(0, 0)` ở góc trên trái).
- **Hành động:** 4 hướng `DIRECTIONS_4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]` (không đi chéo để khoảng cách Manhattan *admissible*).
- **Hàm chi phí bước đi (`step_cost`):** Đường thường / trạm = `1.0`; khu vực hạn chế / nguy hiểm (`CELL_RESTRICTED = 2`) = `5.0`.
- **Quản lý pin & rác (`core/robot_controller.py`):** Mỗi bước tiêu hao `1.0` pin; khi `current_load >= max_capacity` (đầy rác) robot cần về điểm tập kết gần nhất (`CELL_DUMP`) để đổ về `0`; khi `battery <= 20% max_battery` robot cần về trạm sạc gần nhất (`CELL_CHARGE`) nạp đầy.

---

### CHƯƠNG 2: CƠ SỞ LÝ THUYẾT & THIẾT KẾ 6 NHÓM THUẬT TOÁN AI

> **Quy cách trình bày bắt buộc cho Chương 2:**
> - Tách **mục cấp 3 riêng (`2.1.1`, `2.1.2`, ...)** cho từng thuật toán.
> - Đối với **6 thuật toán của Tuấn (`[Tuấn]`)**, mỗi mục cấp 3 phải trình bày đầy đủ 5 ý: **(a)** Khái niệm & vai trò trong bài toán T6, **(b)** Hộp mã giả chuẩn *Russell & Norvig (2020)*, **(c)** Thiết kế cài đặt chi tiết (cấu trúc dữ liệu, hàm/biến chính trong code, xử lý trường hợp biên), **(d)** Độ phức tạp thời gian & không gian, **(e)** Ưu điểm & hạn chế.
> - Đối với **6 thuật toán của Duy (`[PHẦN DUY ĐIỀN]`)**, **KHÔNG viết nội dung** — chỉ tạo tiêu đề mục cấp 3 và 1 khung hộp trống để Duy tự điền.

#### 2.1. Nhóm 1 – Tìm kiếm không có thông tin (Uninformed Search)

##### 2.1.1. Thuật toán Breadth-First Search – BFS `[Tuấn – Viết chi tiết]`
- **Vai trò trong T6:** Tìm đường đi cơ bản từ vị trí robot đến điểm rác hoặc trạm khi chưa có thông tin heuristic; đóng vai trò mốc chuẩn (*baseline*) để so sánh với Greedy và A\*.
- **Mã giả chuẩn (Russell & Norvig 2020, Figure 3.9 – `BREADTH-FIRST-SEARCH`):** Đưa hộp mã giả chuẩn dùng hàng đợi FIFO `frontier` và tập `reached`.
- **Chi tiết cài đặt (`waste_robot_sim/algorithms/uninformed/bfs.py`):**
  - `frontier = deque([start])`: dùng `collections.deque` để `popleft()` đạt $O(1)$ (nhanh hơn `list.pop(0)` tốn $O(n)$).
  - `reached = {start}` (`set`): đánh dấu ngay lúc đưa vào hàng đợi để tránh 1 ô bị nhiều láng giềng đẩy trùng nhiều lần.
  - `parent = {start: None}` (`dict`): lưu vết ô cha để hàm `_reconstruct_path` lần ngược từ `goal` về `start` rồi đảo ngược mảng.
  - `visited_order`: lưu đúng thứ tự mở rộng phục vụ vẽ sóng duyệt trên GUI và đếm `nodes_expanded`.
  - `_calculate_path_cost`: cộng `env.step_cost(cell)` cho `path[1:]` (không tính ô xuất phát).
  - Xử lý trường hợp biên: `start`/`goal` là tường hoặc ngoài biên (`found=False`), `start == goal` (`path=[start], cost=0.0`), đích bị tường bao kín (`found=False`).
- **Độ phức tạp:** Thời gian $O(V + E)$, Không gian $O(V)$ với $V = \text{rows} \times \text{cols}$, $E \le 4V$.
- **Ưu – nhược điểm:** Hoàn chỉnh trên lưới hữu hạn, luôn tìm ra đường **ít bước nhất**; nhược điểm là mở rộng tỏa tròn tốn bộ nhớ và không xét trọng số khu nguy hiểm (`5.0`).

##### 2.1.2. Thuật toán Depth-First Search – DFS `[PHẦN DUY ĐIỀN – Chỉ để tiêu đề và khung trống]`

---

#### 2.2. Nhóm 2 – Tìm kiếm có thông tin (Informed Search)

##### 2.2.1. Thiết kế hàm Heuristic (Khoảng cách Manhattan) `[Tuấn – Viết chi tiết]`
- **Công thức (`waste_robot_sim/algorithms/informed/heuristics.py`):**
  $$h(n) = (|r_n - r_{\text{goal}}| + |c_n - c_{\text{goal}}|) \times 1.0$$
- **Lý do chọn Manhattan thay vì Euclidean:** Robot di chuyển 4 hướng trên lưới (không đi chéo), nên Manhattan phản ánh sát số bước thực tế hơn và không cần phép căn bậc hai.
- **Chứng minh tính chấp nhận được (*Admissible*) & nhất quán (*Consistent*):** Vì mọi bước đi đều có chi phí $\ge 1.0$ (đường thường `1.0`, khu nguy hiểm `5.0`), khoảng cách Manhattan không bao giờ ước lượng vượt quá chi phí thực tế $h^*(n)$ → $h(n) \le h^*(n)$.

##### 2.2.2. Thuật toán Greedy Best-First Search `[Tuấn – Viết chi tiết]`
- **Vai trò trong T6:** Dẫn hướng robot lao nhanh về phía điểm rác dựa hoàn toàn vào ước lượng khoảng cách $h(n)$, giúp giảm mạnh số ô phải duyệt trên bản đồ lớn.
- **Mã giả chuẩn (Russell & Norvig 2020, Section 3.5.1 – Best-First Search với $f(n) = h(n)$):** Đưa hộp mã giả chuẩn dùng hàng đợi ưu tiên theo $h(n)$.
- **Chi tiết cài đặt (`waste_robot_sim/algorithms/informed/greedy.py`):**
  - `frontier`: min-heap `heapq` chứa bộ 3 phần tử `(h_cost, counter, pos)`.
  - Biến `counter` tăng dần giúp phá hòa (*tie-breaking*) ổn định theo thứ tự FIFO khi nhiều ô có cùng $h(n)$.
  - Dùng `reached` (`set`) và `parent` (`dict`) tương tự BFS để chống lặp vô hạn và truy ngược lộ trình; xử lý đầy đủ 3 trường hợp biên.
- **Độ phức tạp:** Thời gian $O((V + E)\log V)$ trong trường hợp xấu nhất, Không gian $O(V)$.
- **Ưu – nhược điểm:** Rất nhanh, giảm `6–10` lần số node mở rộng so với BFS trên bản đồ `20x20` và `30x30`; nhược điểm là **không đảm bảo tối ưu** vì bỏ qua chi phí đã đi $g(n)$ (có thể đi đường vòng quanh tường chữ U hoặc cắt qua khu nguy hiểm).

##### 2.2.3. Thuật toán A\* Search `[PHẦN DUY ĐIỀN – Chỉ để tiêu đề và khung trống]`

---

#### 2.3. Nhóm 3 – Tìm kiếm cục bộ (Local Search)

##### 2.3.1. Thuật toán Steepest-Ascent Hill-Climbing `[Tuấn – Viết chi tiết]`
- **Vai trò trong T6:** Tối ưu **thứ tự ghé thăm** nhiều điểm thu gom rác (`trash_ids`) cho 1 robot (bài toán dạng Người bán hàng – TSP) nhằm giảm tổng quãng đường và năng lượng pin.
- **Mã giả chuẩn (Russell & Norvig 2020, Figure 4.2 – `HILL-CLIMBING`):** Đưa hộp mã giả chuẩn (`current <- problem.INITIAL`, chọn `neighbor` có `VALUE` cao nhất, dừng khi `VALUE(neighbor) <= VALUE(current)`).
- **Chi tiết cài đặt (`waste_robot_sim/algorithms/local_search/hill_climbing.py`):**
  - Biểu diễn trạng thái: hoán vị danh sách `trash_ids` (VD: `["T5", "T1", "T4", "T2", "T3"]`).
  - Hàm mục tiêu: $\text{VALUE}(\text{state}) = -\text{route\_cost}(\text{state})$ (tối đa hóa `VALUE` tương đương tối thiểu hóa tổng chi phí đường đi).
  - Hàm `_segment_cost`: tính chi phí thực tế giữa 2 điểm (ưu tiên gọi `a_star`, tự fallback sang `bfs` nếu cần) và **lưu cache** vào từ điển `cache[(a, b)]` để không phải tìm đường lặp lại.
  - Hàm `_generate_neighbors`: sinh tất cả $n(n-1)/2$ trạng thái lân cận bằng phép hoán đổi cặp (*pairwise swap*).
  - Trường hợp biên: 0 hoặc 1 điểm rác trả về ngay với `iterations = 0`.
- **Độ phức tạp:** Mỗi vòng lặp đánh giá $O(n^2)$ lân cận với $n$ là số điểm rác; hội tụ rất nhanh (chỉ `3–5` vòng trên bản đồ test).
- **Ưu – nhược điểm:** Đơn giản, chạy nhanh, luôn cải thiện hoặc bằng trạng thái ban đầu; nhược điểm là dễ kẹt ở **cực trị địa phương (*local optimum*)** hoặc **vùng bằng phẳng (*plateau*)** do chỉ chấp nhận bước đi tốt hơn.

##### 2.3.2. Thuật toán Simulated Annealing `[PHẦN DUY ĐIỀN – Chỉ để tiêu đề và khung trống]`

---

#### 2.4. Nhóm 4 – Bài toán thỏa mãn ràng buộc (Constraint Satisfaction Problems – CSP)

##### 2.4.1. Mô hình hóa bài toán CSP phân công đa robot `[Tuấn – Viết chi tiết]`
- **Biến (*Variables*):** Tập các điểm rác chưa thu gom $X = \{T_1, T_2, \dots, T_n\}$.
- **Miền giá trị (*Domains*):** Tập các robot hiện có $D_i = \{R_1, R_2, \dots, R_m\}$ cho mỗi điểm rác $T_i$.
- **Ràng buộc (*Constraints*):**
  1. **Ràng buộc dung tích chứa rác:** Với mỗi robot $r$, $\text{current\_load}_r + \sum_{T_i \text{ gán cho } r} \text{amount}(T_i) \le \text{max\_capacity}_r$.
  2. **Ràng buộc năng lượng pin:** Tổng năng lượng ước lượng theo khoảng cách Manhattan cho chuỗi điểm rác được gán cho robot $r$ nhân `DEFAULT_BATTERY_COST_PER_STEP` $\le \text{battery}_r$.

##### 2.4.2. Thuật toán Backtracking Search `[Tuấn – Viết chi tiết]`
- **Vai trò trong T6:** Tự động phân chia hợp lệ các điểm rác cho nhiều robot sao cho không robot nào bị quá tải thùng rác hoặc hết pin giữa đường.
- **Mã giả chuẩn (Russell & Norvig 2020, Figure 6.5 – `BACKTRACKING-SEARCH` & `BACKTRACK`):** Đưa hộp mã giả chuẩn với `SELECT-UNASSIGNED-VARIABLE`, `ORDER-DOMAIN-VALUES`, gán thử và xóa phép gán khi nhánh con thất bại.
- **Chi tiết cài đặt (`waste_robot_sim/algorithms/csp/backtracking.py`):**
  - `_is_consistent(env, trash_id, robot_id, assignment)`: kiểm tra đồng thời 2 ràng buộc dung tích và pin trước khi đi sâu vào nhánh đệ quy.
  - `_backtrack(...)`: đệ quy gán lần lượt từng biến; mỗi khi nhánh con trả về `None` (`failure`), thực hiện `del assignment[var]` và tăng `stats["backtracks"] += 1` để đo số lần quay lui.
  - Xử lý trường hợp biên: không còn rác (`feasible=True`), không có robot hoặc tổng rác vượt khả năng (`feasible=False` kèm `reason`).
- **Độ phức tạp:** Trường hợp xấu nhất $O(d^n)$ (với $d$ số robot, $n$ số điểm rác); không gian $O(n)$ theo độ sâu ngăn xếp đệ quy.
- **Ưu – nhược điểm:** Đảm bảo tìm ra lời giải nếu tồn tại (hoàn chỉnh); nhược điểm là có thể quay lui nhiều khi số điểm rác lớn và ràng buộc chặt vì chưa loại sớm miền giá trị bất hợp lệ.

##### 2.4.3. Thuật toán Forward Checking `[PHẦN DUY ĐIỀN – Chỉ để tiêu đề và khung trống]`

---

#### 2.5. Nhóm 5 – Tìm kiếm trong môi trường phức tạp (Complex Environment Search)

##### 2.5.1. Thuật toán Online Re-planning `[Tuấn – Viết chi tiết]`
- **Vai trò trong T6:** Xử lý môi trường khu dân cư **động**, nơi người đi bộ, phương tiện di chuyển liên tục hoặc tuyến đường bị chặn đột xuất làm lộ trình tính sẵn trước đó không còn đi được.
- **Cơ sở lý thuyết (Russell & Norvig 2020, Chương 4 – Online Search & Dynamic Re-planning):** Xen kẽ giữa tính toán (*planning*) và thực thi (*acting*), chỉ lập lại kế hoạch khi trạng thái môi trường thực tế làm vô hiệu hóa kế hoạch hiện tại.
- **Chi tiết cài đặt (`waste_robot_sim/algorithms/complex_env/online_replanning.py`):**
  - `_is_path_still_clear(env, current_path)`: kiểm tra mọi ô phía trước trong lộ trình cũ với `include_dynamic=True` (xét cả tường mới lẫn vật cản động).
  - Nếu đường cũ vẫn thông → tiếp tục đi, không cần tính lại (`metadata["replan_count"] = 0`).
  - Nếu đường cũ bị chặn (hoặc chưa có đường) → gọi `_find_path_avoiding_obstacles` lập lại đường vòng an toàn mới né toàn bộ vật cản động hiện tại và ghi `metadata["replan_count"] = 1`.
- **Độ phức tạp:** $O(L)$ để kiểm tra đường cũ (với $L$ là độ dài đường), và $O(V + E)$ mỗi khi phải lập lại lộ trình.
- **Ưu – nhược điểm:** Phản ứng nhanh, tránh được 100% va chạm tĩnh và đường bị chặn bất ngờ, tiết kiệm chi phí tính toán khi đường thông; nhược điểm là giả định robot biết vị trí vật cản động hiện tại trên bản đồ.

##### 2.5.2. Thuật toán Partially Observable Search `[PHẦN DUY ĐIỀN – Chỉ để tiêu đề và khung trống]`

---

#### 2.6. Nhóm 6 – Tìm kiếm đối kháng (Adversarial Search)

##### 2.6.1. Thuật toán Minimax + Alpha-Beta Pruning `[Tuấn – Viết chi tiết]`
- **Vai trò trong T6:** Hỗ trợ robot ra quyết định từng bước đi an toàn ở khoảng cách gần khi đối mặt với các tác nhân gây cản trở có hành vi khó dự đoán (người đi bộ, phương tiện).
- **Mã giả chuẩn (Russell & Norvig 2020, Figure 5.7 – `ALPHA-BETA-SEARCH`, `MAX-VALUE`, `MIN-VALUE`):** Đưa hộp mã giả chuẩn có cắt tỉa `v >= beta` và `v <= alpha`.
- **Chi tiết cài đặt (`waste_robot_sim/algorithms/adversarial/alpha_beta.py`):**
  - **Mô hình trò chơi 2 người:** **MAX** = Robot (tối đa hóa điểm an toàn & tiến gần đích); **MIN** = Vật cản động gần robot nhất (`_nearest_obstacle`, giả định đi nước xấu nhất để chặn/áp sát robot). Tập hành động của robot luôn bao gồm cả tùy chọn **đứng yên** (`pos`) để làm cơ chế an toàn (*fail-safe*) khi bị bao vây.
  - **Hàm đánh giá trạng thái `evaluate_state(env, robot_pos, goal, obs_pos)`:**
    - Đạt tới đích (`robot_pos == goal`): `+1000.0`
    - Va chạm vật cản (`robot_pos == obs_pos`): `-1000.0`
    - Khoảng cách tới đích: `-10.0 × Manhattan(robot_pos, goal)`
    - Phạt khoảng cách an toàn tới vật cản: `-50.0` nếu cách 1 ô, `-15.0` nếu cách 2 ô
    - Phạt đứng trong khu nguy hiểm (`CELL_RESTRICTED`): `-5.0`
  - **Cắt tỉa Alpha-Beta:** Giới hạn độ sâu tìm kiếm (`depth = 3`), cắt nhánh ngay khi `v >= beta` ở nút MAX hoặc `v <= alpha` ở nút MIN.
- **Độ phức tạp:** Trường hợp xấu nhất $O(b^d)$, trường hợp sắp xếp nước đi tốt nhất giảm còn $O(b^{d/2})$ (với nhánh $b \le 5$, độ sâu $d = 3$).
- **Ưu – nhược điểm:** Đảm bảo an toàn tuyệt đối (0 va chạm) theo kịch bản xấu nhất và cho kết quả hệt Minimax nhưng nhanh hơn nhiều; nhược điểm là giả định vật cản luôn cố tình cản đường (bi quan), đôi khi khiến robot đi vòng xa hơn mức cần thiết.

##### 2.6.2. Thuật toán Expectimax `[PHẦN DUY ĐIỀN – Chỉ để tiêu đề và khung trống]`

---

### CHƯƠNG 3: THIẾT KẾ & XÂY DỰNG HỆ THỐNG MÔ PHỎNG `[Phụ trách: Duy + Tuấn]`

#### 3.1. Kiến trúc tổng thể & Cấu trúc thư mục (`waste_robot_sim/`)
- Kiến trúc tách lớp 4 tầng độc lập: `core/` (môi trường, robot, vật cản động, hợp đồng `SearchResult`/`OptimizationResult`/`AllocationResult`) → `algorithms/` (6 thư mục nhóm, tách 12 file riêng biệt chống xung đột Git) → `ui/` (giao diện Pygame) → `benchmarks/` & `tests/` (37 unit test tự động `pytest` đạt 100%).
- `[CHÈN HÌNH 3.1: Sơ đồ kiến trúc hệ thống 4 tầng]`

#### 3.2. Bộ bản đồ khu dân cư chuẩn (JSON) `[Tuấn – Viết chi tiết]`
- 3 bản đồ kiểm thử: `map_small_10x10.json` (2 robot, 5 rác), `map_medium_20x20.json` (3 robot, 8 rác), `map_large_30x30.json` (3 robot, 8 rác), có đầy đủ khu nguy hiểm (`2`), điểm tập kết (`3`), trạm sạc (`4`), vật cản động.

#### 3.3. Thiết kế giao diện mô phỏng trực quan (Pygame) `[PHẦN DUY ĐIỀN – Chỉ để tiêu đề và khung trống]`

---

### CHƯƠNG 4: THỰC NGHIỆM, SO SÁNH & ĐÁNH GIÁ KẾT QUẢ `[Phụ trách: Tuấn]`

> **Lưu ý cho Claude:** Dưới đây là **số liệu đo thực tế 100%** đã chạy từ `waste_robot_sim/benchmarks/run_benchmarks.py` trên Python 3.12.8. Các dòng ghi `[CHỜ DUY]` hãy giữ nguyên dạng placeholder nổi bật để nhóm điền nốt sau khi merge phần Duy.

#### 4.1. Bảng 4.1 – So sánh Uninformed Search vs Informed Search

| Bản đồ | Thuật toán | Tìm thấy | Số bước | Tổng chi phí (`Path Cost`) | Số node mở rộng (`Nodes Expanded`) | Thời gian (`ms`) |
|---|---|---|---:|---:|---:|---:|
| `10x10` | BFS `[Tuấn]` | Có | 15 | 19.0 | 72 | 0.354 |
| `10x10` | DFS `[Duy]` | `[CHỜ DUY]` | — | — | — | — |
| `10x10` | Greedy `[Tuấn]` | Có | 15 | 19.0 | 16 | 0.131 |
| `10x10` | A\* `[Duy]` | `[CHỜ DUY]` | — | — | — | — |
| `20x20` | BFS `[Tuấn]` | Có | 35 | 35.0 | 264 | 1.435 |
| `20x20` | DFS `[Duy]` | `[CHỜ DUY]` | — | — | — | — |
| `20x20` | Greedy `[Tuấn]` | Có | 37 | 45.0 | 41 | 0.721 |
| `20x20` | A\* `[Duy]` | `[CHỜ DUY]` | — | — | — | — |
| `30x30` | BFS `[Tuấn]` | Có | 42 | 58.0 | 493 | 2.915 |
| `30x30` | DFS `[Duy]` | `[CHỜ DUY]` | — | — | — | — |
| `30x30` | Greedy `[Tuấn]` | Có | 44 | 52.0 | 48 | 0.423 |
| `30x30` | A\* `[Duy]` | `[CHỜ DUY]` | — | — | — | — |

- `[CHÈN HÌNH 4.1: Biểu đồ waste_robot_sim/benchmarks/results/pathfinding_comparison.png]`
- **Phân tích kết quả thực nghiệm:**
  - Trên bản đồ `20x20`, **Greedy** giảm số node mở rộng hơn **6.4 lần** so với **BFS** (`41` vs `264`) và nhanh gấp đôi (`0.721 ms` vs `1.435 ms`), nhưng đi nhiều bước hơn (`37` vs `35`) và tổng chi phí cao hơn (`45.0` vs `35.0`) do tính tham lam bỏ qua $g(n)$.
  - Trên bản đồ `30x30`, **Greedy** giảm số node mở rộng hơn **10 lần** so với **BFS** (`48` vs `493`, thời gian `0.423 ms` vs `2.915 ms`).

#### 4.2. Bảng 4.2 – So sánh Local Search (Tối ưu thứ tự thu gom)

| Bản đồ | Thuật toán | Số điểm rác | Tổng chi phí sau tối ưu | Số vòng lặp | Thời gian (`ms`) |
|---|---|---:|---:|---:|---:|
| `10x10` | Hill-Climbing `[Tuấn]` | 5 | 35.0 | 3 | 4.544 |
| `10x10` | Simulated Annealing `[Duy]` | 5 | `[CHỜ DUY]` | — | — |
| `20x20` | Hill-Climbing `[Tuấn]` | 8 | 91.0 | 5 | 64.099 |
| `20x20` | Simulated Annealing `[Duy]` | 8 | `[CHỜ DUY]` | — | — |
| `30x30` | Hill-Climbing `[Tuấn]` | 8 | 143.0 | 5 | 128.326 |
| `30x30` | Simulated Annealing `[Duy]` | 8 | `[CHỜ DUY]` | — | — |

#### 4.3. Bảng 4.3 – So sánh CSP (Phân công đa robot)

| Bản đồ | Thuật toán | Số robot / Số rác | Hợp lệ | Số lần quay lui (`Backtracks`) | Thời gian (`ms`) |
|---|---|---|---:|---:|---:|
| `10x10` | Backtracking `[Tuấn]` | 2 / 5 | Có | 3 | 0.063 |
| `10x10` | Forward Checking `[Duy]` | 2 / 5 | `[CHỜ DUY]` | — | — |
| `20x20` | Backtracking `[Tuấn]` | 3 / 8 | Có | 0 | 0.054 |
| `20x20` | Forward Checking `[Duy]` | 3 / 8 | `[CHỜ DUY]` | — | — |
| `30x30` | Backtracking `[Tuấn]` | 3 / 8 | Có | 0 | 0.047 |
| `30x30` | Forward Checking `[Duy]` | 3 / 8 | `[CHỜ DUY]` | — | — |

#### 4.4. Bảng 4.4 – Đánh giá Complex Environment & Adversarial Search (Bản đồ `10x10` có vật cản động)

| Thuật toán | Tới đích | Số bước đi | Số lần lập lại đường | Số va chạm | Thời gian (`ms`) |
|---|---|---:|---:|---:|---:|
| Online Re-planning `[Tuấn]` | Có | 15 | 1 | **0** | 0.841 |
| Partially Observable `[Duy]` | `[CHỜ DUY]` | — | — | — | — |
| Alpha-Beta Pruning `[Tuấn]` | Có | 21 | 0 | **0** | 4.267 |
| Expectimax `[Duy]` | `[CHỜ DUY]` | — | — | — | — |

- **Nhận xét:** Cả **Online Re-planning** và **Alpha-Beta Pruning** đều đưa robot tới đích thành công với **0 va chạm**. **Alpha-Beta** đi nhiều bước hơn (`21` vs `15`) do giả định bi quan (*worst-case*) luôn giữ khoảng cách an toàn rộng hơn trước vật cản động.

---

### CHƯƠNG 5: ĐẠO ĐỨC, AN TOÀN AI & KHÍA CẠNH PHÁP LÝ (CLO2) `[PHẦN DUY ĐIỀN – Chỉ để tiêu đề các mục con 5.1, 5.2, 5.3 và khung trống]`

- **5.1. An toàn vật lý trong khu dân cư** `[PHẦN DUY ĐIỀN]`
- **5.2. Quyền riêng tư & Bảo vệ dữ liệu cảm biến** `[PHẦN DUY ĐIỀN]`
- **5.3. Trách nhiệm pháp lý & Minh bạch thuật toán** `[PHẦN DUY ĐIỀN]`

---

### CHƯƠNG 6: KẾT LUẬN & HƯỚNG PHÁT TRIỂN `[Cả 2 người]`

- **6.1. Kết quả đạt được:** Hoàn thiện kiến trúc mô phỏng chuẩn hóa, cài đặt đủ 6 nhóm thuật toán AI bám sát *Russell & Norvig (2020)*, bộ kiểm thử tự động `pytest` (37/37 pass cho phần lõi & 6 thuật toán A) và bộ benchmark định lượng.
- **6.2. Hạn chế:** Mô phỏng trên lưới 2D rời rạc 4 hướng, chưa xét động học bánh xe liên tục và điều kiện thời tiết thực tế.
- **6.3. Hướng phát triển:**
  - Tích hợp phần cứng **ESP32-CAM** mô phỏng hệ thống Camera giám sát đô thị thông minh (Smart City CCTV) chụp sa bàn tạo bản đồ JSON tự động.
  - Nâng cấp lên **LiDAR + SLAM (ROS 2 / Gazebo)** để robot tự lập bản đồ cục bộ và dùng **Computer Vision (YOLO)** nhận diện & phân loại rác.

---

### TÀI LIỆU THAM KHẢO (CHUẨN APA)
1. Russell, S. J., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
2. Lapan, M. (2020). *Deep Reinforcement Learning Hands-On* (2nd ed.). Packt Publishing Ltd.
3. Khoa Công nghệ Thông tin – Trường ĐH Sư phạm Kỹ thuật TP.HCM. (2025). *Đề cương chi tiết môn học Trí tuệ nhân tạo (ARIN230585)*.

### PHỤ LỤC: BẢNG ĐÁNH GIÁ ĐÓNG GÓP THÀNH VIÊN
- Bảng gồm cột: STT | Họ và tên | MSSV | Công việc đảm nhận | Tỷ lệ đóng góp (50% / 50%).
