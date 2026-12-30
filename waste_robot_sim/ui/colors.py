"""Bảng màu hiện đại (Dark Command HUD + Daylight Neighborhood Map) - [Thành viên B - Duy]."""

from typing import List, Tuple

Color = Tuple[int, int, int]

# Nền cửa sổ & khung bản đồ
BG_COLOR: Color = (15, 23, 42)              # Slate-900
MAP_BG_COLOR: Color = (22, 32, 50)          # Khung tối bao quanh bản đồ
MAP_FRAME_BORDER: Color = (51, 65, 85)      # Viền khung bản đồ
MAP_SHADOW_COLOR: Color = (8, 13, 24)

# Lưới đường phố & công trình khu dân cư
GRID_LINE: Color = (203, 213, 225)
CELL_EMPTY_COLOR: Color = (229, 236, 244)   # Mặt đường nhựa sáng sạch
CELL_EMPTY_ALT: Color = (224, 232, 241)     # Độ tương phản nhẹ giữa các ô đường
ROAD_DASH_COLOR: Color = (255, 255, 255)    # Vạch kẻ phân làn trắng
ROAD_CURB_COLOR: Color = (148, 163, 184)    # Viền vỉa hè cạnh dãy nhà
LAWN_COLOR: Color = (167, 215, 167)         # Nền cỏ xanh dịu dưới khuôn viên nhà
TREE_COLOR: Color = (34, 139, 87)           # Cây xanh trang trí góc sân
TREE_HIGHLIGHT: Color = (74, 222, 128)
CELL_WALL_COLOR: Color = (51, 65, 85)       # Mái nhà chính
CELL_WALL_ACCENT: Color = (71, 85, 105)
HOUSE_ROOFS: List[Color] = [
    (168, 88, 68),    # Mái ngói cam đất ấm
    (78, 102, 132),   # Mái xanh đá hiện đại
    (112, 92, 128),   # Mái tím xám thanh lịch
    (74, 118, 112),   # Mái xanh rêu dịu
]
HOUSE_HIGHLIGHT: Color = (226, 232, 240)
HOUSE_SHADOW: Color = (30, 41, 59)
RULER_TEXT_COLOR: Color = (148, 163, 184)
HOVER_CELL_COLOR: Color = (56, 189, 248)
METRIC_ACCENTS: List[Color] = [
    (56, 189, 248),   # Cyan
    (99, 102, 241),   # Indigo
    (16, 185, 129),   # Emerald
    (245, 158, 11),   # Amber
]

CELL_RESTRICTED_COLOR: Color = (254, 226, 226)
CELL_RESTRICTED_STRIPE: Color = (239, 68, 68)
CELL_RESTRICTED_BORDER: Color = (248, 113, 113)

CELL_DUMP_COLOR: Color = (16, 185, 129)
CELL_DUMP_DARK: Color = (5, 150, 105)
CELL_CHARGE_COLOR: Color = (250, 204, 21)
CELL_CHARGE_DARK: Color = (202, 138, 4)

# Thực thể trên bản đồ
ROBOT_COLOR: Color = (37, 99, 235)
ROBOT_SECONDARY_COLOR: Color = (99, 102, 241)
ROBOT_ACTIVE_RING: Color = (56, 189, 248)
ROBOT_DOME_COLOR: Color = (15, 23, 42)
ROBOT_LED_COLOR: Color = (125, 211, 252)

TRASH_COLOR: Color = (217, 119, 6)
TRASH_LID_COLOR: Color = (146, 64, 14)
TRASH_COLLECTED_COLOR: Color = (203, 213, 225)

OBSTACLE_COLOR: Color = (239, 68, 68)
PEDESTRIAN_HEAD: Color = (254, 215, 170)
VEHICLE_COLOR: Color = (220, 38, 38)
VEHICLE_WINDOW: Color = (186, 230, 253)

# Lớp trực quan AI
PATH_COLOR: Color = (37, 99, 235)
PATH_GLOW_COLOR: Color = (147, 197, 253)
TRAIL_COLOR: Color = (16, 185, 129)
VISITED_COLOR: Color = (191, 219, 254)
VISITED_RECENT_COLOR: Color = (96, 165, 250)
TARGET_HIGHLIGHT_COLOR: Color = (249, 115, 22)
FOG_COLOR: Color = (15, 23, 42)
FOG_GRID_COLOR: Color = (30, 41, 59)
SENSOR_RING_COLOR: Color = (56, 189, 248)

# Màu phân công CSP theo từng robot
CSP_PALETTE: List[Color] = [
    (59, 130, 246),   # Xanh dương
    (168, 85, 247),   # Tím
    (20, 184, 166),   # Ngọc
    (236, 72, 153),   # Hồng
]

# Màu phân nhóm cho 6 nhóm thuật toán trên nút bấm
GROUP_ACCENTS: List[Color] = [
    (56, 189, 248),   # Nhóm 1: Uninformed
    (59, 130, 246),   # Nhóm 2: Informed
    (245, 158, 11),   # Nhóm 3: Local Search
    (168, 85, 247),   # Nhóm 4: CSP
    (20, 184, 166),   # Nhóm 5: Complex Env
    (244, 63, 94),    # Nhóm 6: Adversarial
]

# Sidebar Dark Command HUD
SIDEBAR_BG_COLOR: Color = (15, 23, 42)
PANEL_BG_COLOR: Color = (30, 41, 59)
PANEL_INNER_COLOR: Color = (22, 32, 50)
PANEL_BORDER_COLOR: Color = (51, 65, 85)
TEXT_PRIMARY_COLOR: Color = (248, 250, 252)
TEXT_SECONDARY_COLOR: Color = (203, 213, 225)
TEXT_MUTED_COLOR: Color = (148, 163, 184)
TEXT_LIGHT_COLOR: Color = (255, 255, 255)
TEXT_DARK_COLOR: Color = (15, 23, 42)

# Status Pill Badges
STATUS_OK_BG: Color = (6, 78, 59)
STATUS_OK_FG: Color = (110, 231, 183)
STATUS_RUN_BG: Color = (30, 58, 138)
STATUS_RUN_FG: Color = (147, 197, 253)
STATUS_WARN_BG: Color = (120, 53, 15)
STATUS_WARN_FG: Color = (253, 230, 138)
STATUS_ERR_BG: Color = (127, 29, 29)
STATUS_ERR_FG: Color = (252, 165, 165)

# Thanh pin & dung tích rác
BAR_BG_COLOR: Color = (15, 23, 42)
BATTERY_HIGH_COLOR: Color = (34, 197, 94)
BATTERY_MID_COLOR: Color = (250, 204, 21)
BATTERY_LOW_COLOR: Color = (239, 68, 68)
LOAD_BAR_COLOR: Color = (245, 158, 11)

# Nút bấm hiện đại trên Dark HUD
BUTTON_BG_COLOR: Color = (30, 41, 59)
BUTTON_HOVER_COLOR: Color = (51, 65, 85)
BUTTON_ACTIVE_COLOR: Color = (37, 99, 235)
BUTTON_BORDER_COLOR: Color = (71, 85, 105)
BUTTON_ACTIVE_BORDER: Color = (96, 165, 250)
BUTTON_TEXT_COLOR: Color = (226, 232, 240)
BUTTON_ACTIVE_TEXT_COLOR: Color = (255, 255, 255)
SHORTCUT_BG_COLOR: Color = (15, 23, 42)

# Banner thông báo lỗi
ERROR_BG_COLOR: Color = (127, 29, 29)
ERROR_BORDER_COLOR: Color = (248, 113, 113)
ERROR_TEXT_COLOR: Color = (254, 226, 226)
