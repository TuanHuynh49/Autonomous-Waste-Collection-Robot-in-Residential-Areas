"""Các hằng số cấu hình chung cho mô phỏng Project T6."""

# Loại ô trên bản đồ lưới
CELL_EMPTY = 0          # Đường đi bình thường
CELL_WALL = 1           # Vật cản tĩnh / nhà dân
CELL_RESTRICTED = 2     # Khu vực hạn chế / nguy hiểm (chi phí cao)
CELL_DUMP = 3           # Điểm tập kết rác
CELL_CHARGE = 4         # Trạm sạc pin

# Chi phí di chuyển & tiêu hao năng lượng mặc định
DEFAULT_STEP_COST = 1.0
RESTRICTED_STEP_COST = 5.0
DEFAULT_BATTERY_COST_PER_STEP = 1.0

# Thông số robot mặc định
DEFAULT_MAX_BATTERY = 100.0
DEFAULT_MAX_CAPACITY = 10.0
DEFAULT_SENSOR_RADIUS = 3

# 4 hướng di chuyển (lên, xuống, trái, phải)
DIRECTIONS_4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
