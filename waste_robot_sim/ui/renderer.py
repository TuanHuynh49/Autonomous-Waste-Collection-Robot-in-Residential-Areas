"""
Renderer vẽ bản đồ khu dân cư, sóng duyệt, đường đi và bảng thông số HUD
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 2 - Ngày 4 (Feature 001 - Phase 3) & Ngày 9

Nhiệm vụ cần làm trong file này:
1. Vẽ bản đồ lưới 2D bên trái (tự co giãn kích thước ô theo map 10x10, 20x20, 30x30):
   - Phân biệt màu rõ ràng: đường đi (0), nhà/tường (1), khu nguy hiểm (2), điểm tập kết (3), trạm sạc (4).
   - Vẽ điểm rác (kèm số lượng/ưu tiên), vật cản động (người đi bộ, phương tiện) và robot.
2. Vẽ lớp trực quan thuật toán:
   - Tô màu các ô đã duyệt theo tiến trình (visited_order[:explored_step]).
   - Vẽ đường đi dự kiến (path) và đánh dấu ô mục tiêu đang chọn (selected_target).
3. Vẽ sidebar bên phải (~320px):
   - Tên bản đồ, thuật toán đang chọn, trạng thái (Ready / Path Found / No Path Found / Error).
   - Thông số robot: vị trí, thanh pin (battery/max_battery), dung tích rác (current_load/max_capacity).
   - Chỉ số tìm đường: Path Cost, Steps, Nodes Expanded, Runtime (ms).
   - Chú thích màu (Legend) và các nút điều khiển từ ui/controls.py.
"""

from core.environment import ResidentialEnvironment


class SimulationRenderer:
    """TODO [Thành viên B]: Cài đặt hàm vẽ bản đồ lưới và HUD bằng Pygame."""

    def __init__(self, cell_size: int = 40) -> None:
        self.cell_size = cell_size

    def render(self, surface, env: ResidentialEnvironment) -> None:
        raise NotImplementedError("TODO: Implement Pygame grid rendering")
