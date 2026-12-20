"""
Mô phỏng vật cản động trong khu dân cư (người đi bộ, phương tiện, đường bị chặn)
Người phụ trách: [Thành viên A]
Lịch trình: Ngày 6 - Ngày 7

Nhiệm vụ cần làm trong file này:
1. Cập nhật vị trí các DynamicObstacle theo từng bước thời gian (step):
   - Người đi bộ ("pedestrian"): di chuyển ngẫu nhiên sang 1 ô kề hợp lệ hoặc đứng yên.
   - Phương tiện ("vehicle"): di chuyển theo tuyến đường hoặc đổi hướng khi gặp tường.
2. Hỗ trợ tạo sự kiện phát sinh (đường bị chặn tạm thời / khu vực tạm hạn chế) để test
   nhóm thuật toán Complex Environment Search (Online Re-planning) và Adversarial Search.
3. Đảm bảo vật cản động không đi xuyên tường và không ra khỏi biên bản đồ.
"""
