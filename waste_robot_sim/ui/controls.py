"""
Quản lý nút bấm sidebar & ánh xạ phím tắt trên giao diện Pygame
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 2 - Ngày 4 (Feature 001 - Phase 3 & Phase 6)

Nhiệm vụ cần làm trong file này:
1. Lớp Button (rect, label, active, hover, callback) để vẽ và bắt sự kiện click chuột.
2. Tạo nhóm nút chọn thuật toán:
   - Phím 1..5 hoặc nút bấm: BFS, DFS, UCS, Greedy, A* (và mở rộng thêm Local Search, CSP, Complex, Adversarial ở Tuần 2).
3. Tạo nhóm nút điều khiển mô phỏng:
   - Space / nút Start-Pause: chạy hoặc tạm dừng animation.
   - Mũi tên phải (Right) / nút Step: đi từng bước (từng ô duyệt hoặc từng bước robot).
   - Phím R / nút Reset: nạp lại bản đồ về trạng thái ban đầu.
   - Phím M / nút Next Map: chuyển sang bản đồ JSON tiếp theo trong thư mục maps/.
   - Phím + / - hoặc nút Speed: điều chỉnh tốc độ steps_per_second (từ 2 đến 30).
"""
