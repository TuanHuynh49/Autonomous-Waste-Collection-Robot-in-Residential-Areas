"""
Renderer đồ họa 2D nâng cao cho mô phỏng Robot thu gom rác khu dân cư (Project T6).
Người phụ trách: [Thành viên B - Duy]

Đặc điểm đồ họa:
- Bản đồ khu dân cư sinh động: nhà dân có mái & bóng đổ 3D nhẹ, vùng nguy hiểm sọc cảnh báo,
  trạm tập kết có biểu tượng thùng rác/tái chế, trạm sạc có biểu tượng tia sét,
  điểm rác dạng thùng rác có nắp, người đi bộ & phương tiện có kính chắn gió,
  robot thông minh có vòng sáng phát xung & đèn LED định hướng.
- Bảng điều khiển Dark Command HUD bên phải: status pill theo màu, thanh pin/rác bo tròn,
  lưới 4 ô thông số trực quan, 12 nút thuật toán chia màu theo 6 nhóm, bảng chú thích gọn.
"""

import math
from typing import Any, List, Optional, Tuple

import pygame

from algorithms.complex_env.partially_observable import UNKNOWN_CELL
from core.config import (
    CELL_CHARGE,
    CELL_DUMP,
    CELL_RESTRICTED,
    CELL_WALL,
)
from core.environment import ResidentialEnvironment
from core.interfaces import Position
from ui.colors import (
    BAR_BG_COLOR,
    BATTERY_HIGH_COLOR,
    BATTERY_LOW_COLOR,
    BATTERY_MID_COLOR,
    BG_COLOR,
    CELL_CHARGE_COLOR,
    CELL_CHARGE_DARK,
    CELL_DUMP_COLOR,
    CELL_DUMP_DARK,
    CELL_EMPTY_ALT,
    CELL_EMPTY_COLOR,
    CELL_RESTRICTED_BORDER,
    CELL_RESTRICTED_COLOR,
    CELL_RESTRICTED_STRIPE,
    CELL_WALL_COLOR,
    CSP_PALETTE,
    ERROR_BG_COLOR,
    ERROR_BORDER_COLOR,
    ERROR_TEXT_COLOR,
    FOG_COLOR,
    FOG_GRID_COLOR,
    GRID_LINE,
    GROUP_ACCENTS,
    HOUSE_HIGHLIGHT,
    HOUSE_ROOFS,
    HOUSE_SHADOW,
    HOVER_CELL_COLOR,
    LAWN_COLOR,
    LOAD_BAR_COLOR,
    MAP_BG_COLOR,
    MAP_FRAME_BORDER,
    MAP_SHADOW_COLOR,
    METRIC_ACCENTS,
    OBSTACLE_COLOR,
    PANEL_BG_COLOR,
    PANEL_BORDER_COLOR,
    PANEL_INNER_COLOR,
    PATH_COLOR,
    PATH_GLOW_COLOR,
    PEDESTRIAN_HEAD,
    ROAD_CURB_COLOR,
    ROAD_DASH_COLOR,
    ROBOT_ACTIVE_RING,
    ROBOT_COLOR,
    ROBOT_DOME_COLOR,
    ROBOT_LED_COLOR,
    ROBOT_SECONDARY_COLOR,
    RULER_TEXT_COLOR,
    SENSOR_RING_COLOR,
    SIDEBAR_BG_COLOR,
    STATUS_ERR_BG,
    STATUS_ERR_FG,
    STATUS_OK_BG,
    STATUS_OK_FG,
    STATUS_RUN_BG,
    STATUS_RUN_FG,
    STATUS_WARN_BG,
    STATUS_WARN_FG,
    TARGET_HIGHLIGHT_COLOR,
    TEXT_DARK_COLOR,
    TEXT_LIGHT_COLOR,
    TEXT_MUTED_COLOR,
    TEXT_PRIMARY_COLOR,
    TEXT_SECONDARY_COLOR,
    TRAIL_COLOR,
    TRASH_COLLECTED_COLOR,
    TRASH_COLOR,
    TRASH_LID_COLOR,
    TREE_COLOR,
    TREE_HIGHLIGHT,
    VEHICLE_COLOR,
    VEHICLE_WINDOW,
    VISITED_COLOR,
    VISITED_RECENT_COLOR,
)
from ui.controls import (
    ALGO_GROUP_STRIDE,
    ALGORITHM_GROUP_TITLES,
    Button,
)


class SimulationRenderer:
    """Vẽ bản đồ khu dân cư đồ họa 2D nâng cao và Dark Command HUD tự co giãn theo màn hình."""

    ALGO_BUTTONS_Y = 258
    PLAYBACK_BUTTONS_Y = 506

    def __init__(
        self,
        window_width: int = 1140,
        window_height: int = 780,
        sidebar_width: int = 360,
        padding: int = 26,
    ) -> None:
        self.window_width = window_width
        self.window_height = window_height
        self.base_sidebar_width = sidebar_width
        self.sidebar_width = sidebar_width
        self.padding = padding

        self.cell_size = 40
        self.grid_origin_x = padding
        self.grid_origin_y = padding
        self._robot_headings: dict = {}

        if not pygame.font.get_init():
            pygame.font.init()
        self._configure_layout()

    def _configure_layout(self) -> None:
        """Tự điều chỉnh cỡ chữ, độ rộng sidebar và kích thước nút cho màn hình lớn / cửa sổ nhỏ."""
        self.is_large_ui = self.window_height >= 920 and self.window_width >= 1360
        if self.is_large_ui:
            self.sidebar_width = max(self.base_sidebar_width, 460)
            self.font_title = pygame.font.SysFont("segoeui", 22, bold=True)
            self.font_heading = pygame.font.SysFont("segoeui", 14, bold=True)
            self.font_metric = pygame.font.SysFont("segoeui", 18, bold=True)
            self.font_body = pygame.font.SysFont("segoeui", 14)
            self.font_small = pygame.font.SysFont("segoeui", 13)
            self.font_btn = pygame.font.SysFont("segoeui", 13, bold=True)
            self.font_badge = pygame.font.SysFont("consolas", 12, bold=True)

            self.ALGO_BUTTONS_Y = 368
            self.algo_group_stride = 54
            self.algo_group_label_h = 20
            self.algo_btn_h = 30
            self.PLAYBACK_BUTTONS_Y = 720
            self.playback_btn_h = 32
            self.playback_gap_y = 6
            self.OBSTACLE_INPUTS_Y = 878
            self.obstacle_input_h = 32
            self.legend_y = 922
            self.legend_row_h = 19
        else:
            self.sidebar_width = self.base_sidebar_width
            self.font_title = pygame.font.SysFont("segoeui", 17, bold=True)
            self.font_heading = pygame.font.SysFont("segoeui", 12, bold=True)
            self.font_metric = pygame.font.SysFont("segoeui", 14, bold=True)
            self.font_body = pygame.font.SysFont("segoeui", 12)
            self.font_small = pygame.font.SysFont("segoeui", 11)
            self.font_btn = pygame.font.SysFont("segoeui", 11)
            self.font_badge = pygame.font.SysFont("consolas", 11, bold=True)

            self.ALGO_BUTTONS_Y = 258
            self.algo_group_stride = 38
            self.algo_group_label_h = 14
            self.algo_btn_h = 22
            self.PLAYBACK_BUTTONS_Y = 506
            self.playback_btn_h = 22
            self.playback_gap_y = 4
            self.OBSTACLE_INPUTS_Y = 614
            self.obstacle_input_h = 24
            self.legend_y = 646
            self.legend_row_h = 14

        self.map_viewport_width = max(320, self.window_width - self.sidebar_width)
        self.map_viewport_height = self.window_height

    def resize(self, window_width: int, window_height: int) -> None:
        """Cập nhật kích thước vùng vẽ khi bật/tắt Fullscreen hoặc kéo giãn cửa sổ."""
        self.window_width = max(720, window_width)
        self.window_height = max(720, window_height)
        self._configure_layout()

    def _compute_grid_layout(self, env: ResidentialEnvironment) -> None:
        """Tính kích thước ô và căn giữa bản đồ trong khung viewport (chừa viền thước tọa độ)."""
        ruler_pad = 18
        avail_w = max(1, self.map_viewport_width - 2 * self.padding - ruler_pad)
        avail_h = max(1, self.map_viewport_height - 2 * self.padding - 32 - ruler_pad)
        self.cell_size = max(10, min(avail_w // env.cols, avail_h // env.rows))

        grid_w = self.cell_size * env.cols
        grid_h = self.cell_size * env.rows
        self.grid_origin_x = (self.map_viewport_width - grid_w) // 2 + ruler_pad // 2
        self.grid_origin_y = (self.map_viewport_height - grid_h) // 2 + 16

    def grid_to_pixel(self, pos: Position) -> Tuple[int, int]:
        """Chuyển tọa độ lưới (row, col) sang góc trên-trái pixel (x, y)."""
        row, col = pos
        return (
            self.grid_origin_x + col * self.cell_size,
            self.grid_origin_y + row * self.cell_size,
        )

    def pixel_to_grid(
        self, x: int, y: int, env: Optional[ResidentialEnvironment]
    ) -> Optional[Position]:
        """Chuyển tọa độ chuột pixel (x, y) sang (row, col) nếu nằm trong lưới."""
        if env is None:
            return None
        rel_x = x - self.grid_origin_x
        rel_y = y - self.grid_origin_y
        if rel_x < 0 or rel_y < 0:
            return None
        col = rel_x // self.cell_size
        row = rel_y // self.cell_size
        if 0 <= row < env.rows and 0 <= col < env.cols:
            return (int(row), int(col))
        return None

    def _lerp_pixel(
        self,
        prev_pos: Optional[Position],
        cur_pos: Position,
        interp: float,
        ease_out: bool = False,
    ) -> Tuple[int, int]:
        """Nội suy mượt giữa ô cũ và ô mới ở 60 FPS (tuyến tính khi đi liên tục, ease-out khi dừng)."""
        cx, cy = self.grid_to_pixel(cur_pos)
        if prev_pos is None or prev_pos == cur_pos or interp >= 1.0:
            return (cx, cy)
        # Chỉ nội suy khi dịch chuyển đúng 1 ô kề (tránh trượt xuyên bản đồ khi Reset)
        if abs(prev_pos[0] - cur_pos[0]) + abs(prev_pos[1] - cur_pos[1]) != 1:
            return (cx, cy)
        px, py = self.grid_to_pixel(prev_pos)
        t = max(0.0, min(1.0, interp))
        if ease_out:
            # Giảm tốc êm ở bước cuối cùng khi chạm đích hoặc bấm Step từng bước
            t = 1.0 - (1.0 - t) * (1.0 - t)
        return (round(px + (cx - px) * t), round(py + (cy - py) * t))

    def render(
        self,
        surface: pygame.Surface,
        env: Optional[ResidentialEnvironment],
        session: Optional[Any] = None,
        buttons: Optional[List[Button]] = None,
        anim_time: float = 0.0,
        mouse_pos: Optional[Tuple[int, int]] = None,
        interp: float = 1.0,
        inputs: Optional[List[Any]] = None,
    ) -> None:
        """Vẽ toàn bộ khung hình: vùng bản đồ đồ họa 2D nâng cao bên trái + Dark HUD bên phải."""
        surface.fill(BG_COLOR)

        map_area = pygame.Rect(0, 0, self.map_viewport_width, self.map_viewport_height)
        pygame.draw.rect(surface, MAP_BG_COLOR, map_area)

        if env is not None:
            self._compute_grid_layout(env)
            hover_cell = (
                self.pixel_to_grid(mouse_pos[0], mouse_pos[1], env)
                if mouse_pos is not None
                else None
            )
            self._draw_map_header_bar(surface, env, session, hover_cell)
            self._draw_map_frame(surface, env)
            self._draw_coordinate_rulers(surface, env)
            self._draw_grid(surface, env, session)
            self._draw_search_overlays(surface, session)
            self._draw_csp_assignments(surface, env, session, interp)
            self._draw_traveled_trail(surface, session, interp)
            self._draw_trash_nodes(surface, env, session)
            self._draw_dynamic_obstacles(surface, env, session, interp)
            self._draw_robots(surface, env, session, anim_time, interp)
            self._draw_sensor_range(surface, env, session, anim_time, interp)
            self._draw_target_marker(surface, session, anim_time)
            if hover_cell is not None:
                self._draw_hover_highlight(surface, hover_cell)
            self._draw_mission_banner(surface, env, session)
        else:
            self._draw_empty_map_placeholder(surface)

        self._draw_sidebar(surface, env, session, buttons or [], inputs or [])

        if session is not None and getattr(session, "error_message", None):
            self._draw_error_banner(surface, session.error_message)

    def _draw_map_header_bar(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        session: Optional[Any],
        hover_cell: Optional[Position] = None,
    ) -> None:
        """Thanh tiêu đề mảnh phía trên bản đồ: tiến độ gom rác, chế độ chạy & ô đang trỏ."""
        collected = sum(1 for t in env.trash_nodes.values() if t.collected)
        total_trash = len(env.trash_nodes)
        mission_tag = (
            "FULL MISSION (F)"
            if (session is not None and getattr(session, "auto_mission", False))
            else "1-TARGET (F)"
        )
        dyn_tag = (
            "DYNAMIC: ON (D)"
            if (session is not None and getattr(session, "dynamic_env", False))
            else "DYNAMIC: OFF (D)"
        )
        left_txt = self.font_heading.render(
            f"TRASH: {collected}/{total_trash}  |  {mission_tag}  |  {dyn_tag}",
            True,
            TEXT_PRIMARY_COLOR,
        )
        surface.blit(left_txt, (self.grid_origin_x, 8))

        if hover_cell is not None:
            hr, hc = hover_cell
            code = env.grid[hr][hc]
            terrain_names = {
                0: "Road (cost 1.0)",
                1: "House / Wall",
                2: "Hazard Zone (cost 5.0)",
                3: "Dump Station",
                4: "Charge Station",
            }
            right_label = f"Cell ({hr}, {hc}) • {terrain_names.get(code, 'Road')}"
            right_col = HOVER_CELL_COLOR
        else:
            right_label = "Left-click road cell to set target"
            right_col = TEXT_MUTED_COLOR

        hint_txt = self.font_small.render(right_label, True, right_col)
        grid_right = self.grid_origin_x + env.cols * self.cell_size
        surface.blit(hint_txt, (max(self.grid_origin_x + 310, grid_right - hint_txt.get_width()), 9))

    def _draw_coordinate_rulers(
        self, surface: pygame.Surface, env: ResidentialEnvironment
    ) -> None:
        """Vẽ thước chỉ số hàng (trái) và cột (trên) giúp đối chiếu tọa độ (row, col) cực dễ."""
        cs = self.cell_size
        step = 1 if cs >= 22 else (2 if cs >= 15 else 5)
        for c in range(0, env.cols, step):
            cx = self.grid_origin_x + c * cs + cs // 2
            lbl = self.font_small.render(str(c), True, RULER_TEXT_COLOR)
            surface.blit(lbl, lbl.get_rect(center=(cx, self.grid_origin_y - 12)))
        for r in range(0, env.rows, step):
            cy = self.grid_origin_y + r * cs + cs // 2
            lbl = self.font_small.render(str(r), True, RULER_TEXT_COLOR)
            surface.blit(lbl, lbl.get_rect(center=(self.grid_origin_x - 14, cy)))

    def _draw_hover_highlight(self, surface: pygame.Surface, cell: Position) -> None:
        x, y = self.grid_to_pixel(cell)
        rect = pygame.Rect(x + 1, y + 1, max(2, self.cell_size - 2), max(2, self.cell_size - 2))
        pygame.draw.rect(surface, HOVER_CELL_COLOR, rect, width=2, border_radius=3)

    def _draw_map_frame(self, surface: pygame.Surface, env: ResidentialEnvironment) -> None:
        """Vẽ bóng đổ & viền khung bo góc quanh bản đồ."""
        grid_w = self.cell_size * env.cols
        grid_h = self.cell_size * env.rows
        shadow_rect = pygame.Rect(
            self.grid_origin_x - 2, self.grid_origin_y + 4, grid_w + 8, grid_h + 6
        )
        pygame.draw.rect(surface, MAP_SHADOW_COLOR, shadow_rect, border_radius=8)
        frame_rect = pygame.Rect(
            self.grid_origin_x - 4, self.grid_origin_y - 4, grid_w + 8, grid_h + 8
        )
        pygame.draw.rect(surface, MAP_FRAME_BORDER, frame_rect, width=2, border_radius=8)

    def _draw_grid(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        session: Optional[Any],
    ) -> None:
        """Vẽ mặt đường, nhà dân 3D giả lập, vùng nguy hiểm sọc chéo, trạm tập kết & trạm sạc."""
        cs = self.cell_size
        known_grid = getattr(session, "known_grid", None) if session is not None else None
        is_po = (
            session is not None
            and getattr(session, "selected_algorithm", "") == "Partially-Observable"
            and known_grid is not None
        )

        for r in range(env.rows):
            for c in range(env.cols):
                x, y = self.grid_to_pixel((r, c))
                rect = pygame.Rect(x, y, cs, cs)

                if is_po and known_grid[r][c] == UNKNOWN_CELL:
                    pygame.draw.rect(surface, FOG_COLOR, rect)
                    pygame.draw.rect(surface, FOG_GRID_COLOR, rect, width=1)
                    continue

                code = env.grid[r][c]
                if code == CELL_WALL:
                    self._draw_house_cell(surface, rect, r, c)
                elif code == CELL_RESTRICTED:
                    self._draw_hazard_cell(surface, rect)
                elif code == CELL_DUMP:
                    self._draw_dump_cell(surface, rect)
                elif code == CELL_CHARGE:
                    self._draw_charge_cell(surface, rect)
                else:
                    self._draw_road_cell(surface, env, rect, r, c)

    def _draw_road_cell(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        rect: pygame.Rect,
        r: int,
        c: int,
    ) -> None:
        """Vẽ mặt đường nhựa có vạch kẻ phân làn mảnh và viền vỉa hè cạnh khu nhà."""
        cs = self.cell_size
        road_col = CELL_EMPTY_COLOR if (r + c) % 2 == 0 else CELL_EMPTY_ALT
        pygame.draw.rect(surface, road_col, rect)
        pygame.draw.rect(surface, GRID_LINE, rect, width=1)

        # Vạch phân làn nét đứt tinh tế khi ô kề cũng là đường
        if cs >= 20:
            dash = max(3, cs // 5)
            cx, cy = rect.center
            if c + 1 < env.cols and env.grid[r][c + 1] != CELL_WALL:
                pygame.draw.line(surface, ROAD_DASH_COLOR, (cx, cy), (cx + dash, cy), 1)
            if r + 1 < env.rows and env.grid[r + 1][c] != CELL_WALL:
                pygame.draw.line(surface, ROAD_DASH_COLOR, (cx, cy), (cx, cy + dash), 1)

        # Viền vỉa hè mảnh ở cạnh tiếp giáp với nhà dân (CELL_WALL)
        if r > 0 and env.grid[r - 1][c] == CELL_WALL:
            pygame.draw.line(surface, ROAD_CURB_COLOR, rect.topleft, rect.topright, 2)
        if r + 1 < env.rows and env.grid[r + 1][c] == CELL_WALL:
            pygame.draw.line(surface, ROAD_CURB_COLOR, rect.bottomleft, rect.bottomright, 2)
        if c > 0 and env.grid[r][c - 1] == CELL_WALL:
            pygame.draw.line(surface, ROAD_CURB_COLOR, rect.topleft, rect.bottomleft, 2)
        if c + 1 < env.cols and env.grid[r][c + 1] == CELL_WALL:
            pygame.draw.line(surface, ROAD_CURB_COLOR, rect.topright, rect.bottomright, 2)

    def _draw_house_cell(
        self, surface: pygame.Surface, rect: pygame.Rect, r: int, c: int
    ) -> None:
        """Vẽ khuôn viên khu dân cư: nền cỏ xanh dịu + mái nhà ngói 3D có sống mái & cây xanh."""
        cs = self.cell_size
        pygame.draw.rect(surface, LAWN_COLOR, rect)

        # Một số ô góc trồng cây xanh công viên nhỏ cho bản đồ sinh động
        if (r * 5 + c * 11) % 13 == 0 and cs >= 20:
            cx, cy = rect.center
            tr = max(4, int(cs * 0.32))
            pygame.draw.circle(surface, HOUSE_SHADOW, (cx + 1, cy + 2), tr)
            pygame.draw.circle(surface, TREE_COLOR, (cx, cy), tr)
            pygame.draw.circle(surface, TREE_HIGHLIGHT, (cx - tr // 3, cy - tr // 3), max(2, tr // 2))
            return

        roof_color = HOUSE_ROOFS[(r * 3 + c * 7) % len(HOUSE_ROOFS)]
        pad = max(2, cs // 9)
        body = pygame.Rect(
            rect.x + pad, rect.y + pad, max(3, cs - 2 * pad), max(3, cs - 2 * pad)
        )
        # Bóng đổ mềm xuống nền cỏ
        shadow = body.move(2, 2)
        pygame.draw.rect(surface, HOUSE_SHADOW, shadow, border_radius=max(2, cs // 10))
        pygame.draw.rect(surface, roof_color, body, border_radius=max(2, cs // 10))

        # Sống mái 2 chiều tạo hiệu ứng mái dốc top-down rõ nét
        if cs >= 18:
            pygame.draw.rect(surface, HOUSE_HIGHLIGHT, body, width=1, border_radius=max(2, cs // 10))
            if (r + c) % 2 == 0:
                pygame.draw.line(
                    surface, HOUSE_HIGHLIGHT, (body.left + 3, body.centery), (body.right - 3, body.centery), 1
                )
            else:
                pygame.draw.line(
                    surface, HOUSE_HIGHLIGHT, (body.centerx, body.top + 3), (body.centerx, body.bottom - 3), 1
                )

    def _draw_hazard_cell(self, surface: pygame.Surface, rect: pygame.Rect) -> None:
        """Vẽ khu vực hạn chế / nguy hiểm (cost=5) nổi bật với sọc chéo đỏ-vàng & biểu tượng '!'."""
        cs = self.cell_size
        pygame.draw.rect(surface, CELL_RESTRICTED_COLOR, rect)
        step = max(6, cs // 3)
        for d in range(step, 2 * cs, step):
            x1 = rect.left + max(0, d - cs)
            y1 = rect.top + min(cs, d)
            x2 = rect.left + min(cs, d)
            y2 = rect.top + max(0, d - cs)
            pygame.draw.line(surface, CELL_RESTRICTED_STRIPE, (x1, y1), (x2, y2), 2)
        pygame.draw.rect(surface, CELL_RESTRICTED_BORDER, rect, width=2)
        if cs >= 22:
            badge_r = max(5, cs // 5)
            pygame.draw.circle(surface, CELL_RESTRICTED_STRIPE, rect.center, badge_r)
            bang = self.font_small.render("!", True, TEXT_LIGHT_COLOR)
            surface.blit(bang, bang.get_rect(center=rect.center))

    def _draw_dump_cell(self, surface: pygame.Surface, rect: pygame.Rect) -> None:
        """Vẽ trạm tập kết rác màu xanh ngọc nổi bật kèm biểu tượng & chữ D."""
        cs = self.cell_size
        pygame.draw.rect(surface, CELL_EMPTY_COLOR, rect)
        pad = max(1, cs // 12)
        pad_rect = rect.inflate(-2 * pad, -2 * pad)
        pygame.draw.rect(surface, CELL_DUMP_COLOR, pad_rect, border_radius=max(3, cs // 6))
        pygame.draw.rect(surface, CELL_DUMP_DARK, pad_rect, width=2, border_radius=max(3, cs // 6))
        if cs >= 16:
            lbl = self.font_badge.render("D", True, TEXT_LIGHT_COLOR)
            surface.blit(lbl, lbl.get_rect(center=rect.center))

    def _draw_charge_cell(self, surface: pygame.Surface, rect: pygame.Rect) -> None:
        """Vẽ trạm sạc pin màu vàng rực kèm biểu tượng tia sét."""
        cs = self.cell_size
        pygame.draw.rect(surface, CELL_EMPTY_COLOR, rect)
        pad = max(1, cs // 12)
        pad_rect = rect.inflate(-2 * pad, -2 * pad)
        pygame.draw.rect(surface, CELL_CHARGE_COLOR, pad_rect, border_radius=max(3, cs // 6))
        pygame.draw.rect(surface, CELL_CHARGE_DARK, pad_rect, width=2, border_radius=max(3, cs // 6))

        # Vẽ tia sét vector gọn ở tâm ô
        cx, cy = rect.center
        s = max(4, cs // 4)
        bolt = [
            (cx + s * 0.15, cy - s),
            (cx - s * 0.55, cy + s * 0.08),
            (cx + s * 0.05, cy + s * 0.08),
            (cx - s * 0.15, cy + s),
            (cx + s * 0.55, cy - s * 0.08),
            (cx - s * 0.05, cy - s * 0.08),
        ]
        pygame.draw.polygon(surface, TEXT_DARK_COLOR, bolt)

    def _draw_search_overlays(self, surface: pygame.Surface, session: Optional[Any]) -> None:
        """Vẽ sóng duyệt với hiệu ứng nổi bật ô mới nhất và đường đi phát sáng 2 lớp."""
        if session is None or getattr(session, "last_result", None) is None:
            return

        result = session.last_result
        cs = self.cell_size
        explored_step = getattr(session, "explored_step", 0)
        visited_slice = result.visited_order[:explored_step]

        # Vẽ các ô đã duyệt (làm nổi 3 ô gần nhất; giữ nguyên biểu tượng trạm D/C rõ nét)
        env = getattr(session, "env", None)
        total_v = len(visited_slice)
        for idx, pos in enumerate(visited_slice):
            x, y = self.grid_to_pixel(pos)
            inset = max(2, cs // 10)
            tile = pygame.Rect(x + inset, y + inset, max(2, cs - 2 * inset), max(2, cs - 2 * inset))
            col = VISITED_RECENT_COLOR if idx >= total_v - 3 and total_v < len(result.visited_order) else VISITED_COLOR
            if env is not None and env.grid[pos[0]][pos[1]] in (CELL_DUMP, CELL_CHARGE):
                pygame.draw.rect(surface, col, tile, width=2, border_radius=max(2, cs // 8))
            else:
                pygame.draw.rect(surface, col, tile, border_radius=max(2, cs // 8))

        # Vẽ đường đi dự kiến 2 lớp (viền glow ngoài + lõi xanh đậm bên trong)
        if result.found and len(result.path) >= 2:
            points = [
                (self.grid_to_pixel(pos)[0] + cs // 2, self.grid_to_pixel(pos)[1] + cs // 2)
                for pos in result.path
            ]
            glow_w = max(4, cs // 5)
            core_w = max(2, cs // 9)
            pygame.draw.lines(surface, PATH_GLOW_COLOR, False, points, glow_w)
            pygame.draw.lines(surface, PATH_COLOR, False, points, core_w)

            dot_r = max(2, cs // 11)
            for idx_pt in range(1, len(points) - 1):
                pt = points[idx_pt]
                pygame.draw.circle(surface, TEXT_LIGHT_COLOR, pt, dot_r)
                pygame.draw.circle(surface, PATH_COLOR, pt, dot_r, width=1)

            # Vẽ mũi tên chỉ hướng di chuyển dọc theo lộ trình
            if cs >= 18:
                arrow_step = max(1, len(points) // 6)
                for idx_pt in range(0, len(points) - 1, arrow_step):
                    p1 = points[idx_pt]
                    p2 = points[idx_pt + 1]
                    mx = (p1[0] + p2[0]) / 2.0
                    my = (p1[1] + p2[1]) / 2.0
                    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
                    sz = max(4, cs // 6)
                    tip = (mx + math.cos(ang) * sz, my + math.sin(ang) * sz)
                    left = (mx + math.cos(ang + 2.4) * sz, my + math.sin(ang + 2.4) * sz)
                    right = (mx + math.cos(ang - 2.4) * sz, my + math.sin(ang - 2.4) * sz)
                    pygame.draw.polygon(surface, PATH_COLOR, [tip, left, right])

    def _draw_csp_assignments(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        session: Optional[Any],
        interp: float = 1.0,
    ) -> None:
        """Vẽ tia phân công theo màu robot và vòng tròn đánh dấu quanh các thùng rác được giao."""
        if session is None:
            return
        alloc = getattr(session, "last_allocation", None)
        if alloc is None or not alloc.feasible:
            return

        cs = self.cell_size
        prev_robots = getattr(session, "prev_robot_positions", {})
        ease_out = not getattr(session, "is_playing", False)
        for idx, (rid, trash_ids) in enumerate(alloc.assignments.items()):
            robot = env.robots.get(rid)
            if robot is None:
                continue
            color = CSP_PALETTE[idx % len(CSP_PALETTE)]
            rx, ry = self._lerp_pixel(prev_robots.get(rid), robot.position, interp, ease_out=ease_out)
            r_center = (rx + cs // 2, ry + cs // 2)
            for tid in trash_ids:
                trash = env.trash_nodes.get(tid)
                if trash is None or trash.collected:
                    continue
                tx, ty = self.grid_to_pixel(trash.position)
                t_center = (tx + cs // 2, ty + cs // 2)
                pygame.draw.line(surface, color, r_center, t_center, 2)
                pygame.draw.circle(surface, color, t_center, max(6, cs // 2 - 2), width=2)

    def _draw_traveled_trail(
        self, surface: pygame.Surface, session: Optional[Any], interp: float = 1.0
    ) -> None:
        if session is None:
            return
        trail = getattr(session, "traveled_path", None)
        if not trail or len(trail) < 2:
            return
        cs = self.cell_size
        points = [
            (self.grid_to_pixel(pos)[0] + cs // 2, self.grid_to_pixel(pos)[1] + cs // 2)
            for pos in trail[:-1]
        ]
        # Chỉ nội suy đoạn cuối khi robot thực sự đang trượt từ trail[-2] -> trail[-1]
        active_robot = getattr(session, "active_robot", None)
        prev_robots = getattr(session, "prev_robot_positions", {})
        if (
            active_robot is not None
            and active_robot.position == trail[-1]
            and prev_robots.get(active_robot.robot_id) == trail[-2]
        ):
            ease_out = not getattr(session, "is_playing", False)
            lx, ly = self._lerp_pixel(trail[-2], trail[-1], interp, ease_out=ease_out)
        else:
            lx, ly = self.grid_to_pixel(trail[-1])
        points.append((lx + cs // 2, ly + cs // 2))
        pygame.draw.lines(surface, TRAIL_COLOR, False, points, max(2, cs // 9))

    def _draw_trash_nodes(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        session: Optional[Any],
    ) -> None:
        """Vẽ điểm rác dạng thùng rác có nắp & bóng đổ (mờ đi khi đã thu gom)."""
        cs = self.cell_size
        for trash in env.trash_nodes.values():
            x, y = self.grid_to_pixel(trash.position)
            cx = x + cs // 2
            cy = y + cs // 2

            if trash.collected:
                # Đã gom: vẽ dấu chấm nhỏ màu xám nhạt
                pygame.draw.circle(surface, TRASH_COLLECTED_COLOR, (cx, cy), max(3, cs // 6))
                continue

            bw = max(8, int(cs * 0.52))
            bh = max(8, int(cs * 0.48))
            body = pygame.Rect(cx - bw // 2, cy - bh // 2 + 2, bw, bh)
            lid = pygame.Rect(cx - bw // 2 - 2, body.top - max(3, cs // 10), bw + 4, max(3, cs // 10))

            # Bóng đổ dưới thùng rác
            pygame.draw.ellipse(
                surface, (148, 163, 184), pygame.Rect(body.left + 1, body.bottom - 2, bw, 4)
            )
            pygame.draw.rect(surface, TRASH_COLOR, body, border_radius=3)
            pygame.draw.rect(surface, TRASH_LID_COLOR, lid, border_radius=2)
            pygame.draw.rect(surface, TEXT_LIGHT_COLOR, body, width=1, border_radius=3)

            if cs >= 28:
                txt = self.font_small.render(trash.trash_id, True, TEXT_LIGHT_COLOR)
                surface.blit(txt, txt.get_rect(center=body.center))

    def _draw_dynamic_obstacles(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        session: Optional[Any],
        interp: float = 1.0,
    ) -> None:
        """Vẽ người đi bộ (đầu + vai) và phương tiện (thân xe + kính chắn gió) trượt mượt 60 FPS."""
        cs = self.cell_size
        known_grid = getattr(session, "known_grid", None) if session is not None else None
        is_po = (
            session is not None
            and getattr(session, "selected_algorithm", "") == "Partially-Observable"
            and known_grid is not None
        )
        active_robot = session.active_robot if session is not None else None
        prev_obs = getattr(session, "prev_obstacle_positions", {}) if session is not None else {}
        ease_out = not getattr(session, "is_playing", False) if session is not None else False

        for obs in env.dynamic_obstacles:
            if is_po and active_robot is not None:
                dist = abs(obs.position[0] - active_robot.position[0]) + abs(
                    obs.position[1] - active_robot.position[1]
                )
                if dist > active_robot.sensor_radius:
                    continue

            x, y = self._lerp_pixel(
                prev_obs.get(obs.obstacle_id), obs.position, interp, ease_out=ease_out
            )
            cx = x + cs // 2
            cy = y + cs // 2

            if obs.kind == "vehicle":
                w = max(12, int(cs * 0.74))
                h = max(8, int(cs * 0.48))
                # Bóng xe
                pygame.draw.rect(
                    surface, (148, 163, 184), pygame.Rect(cx - w // 2 + 1, cy - h // 2 + 2, w, h), border_radius=4
                )
                car = pygame.Rect(cx - w // 2, cy - h // 2, w, h)
                pygame.draw.rect(surface, VEHICLE_COLOR, car, border_radius=4)
                # Kính chắn gió
                win = pygame.Rect(car.x + w // 4, car.y + 2, max(4, w // 2), max(3, h - 4))
                pygame.draw.rect(surface, VEHICLE_WINDOW, win, border_radius=2)
                pygame.draw.rect(surface, TEXT_LIGHT_COLOR, car, width=1, border_radius=4)
            else:
                # Người đi bộ: vai hình bầu dục + đầu tròn
                sw = max(10, int(cs * 0.56))
                sh = max(6, int(cs * 0.34))
                pygame.draw.ellipse(
                    surface, OBSTACLE_COLOR, pygame.Rect(cx - sw // 2, cy - sh // 2 + 1, sw, sh)
                )
                head_r = max(3, int(cs * 0.18))
                pygame.draw.circle(surface, PEDESTRIAN_HEAD, (cx, cy - 1), head_r)
                pygame.draw.circle(surface, TEXT_DARK_COLOR, (cx, cy - 1), head_r, width=1)

    def _draw_robots(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        session: Optional[Any],
        anim_time: float,
        interp: float = 1.0,
    ) -> None:
        """Vẽ robot thu gom rác thông minh trượt mượt 60 FPS (thân tròn, dome, đèn LED, pin mini)."""
        cs = self.cell_size
        active_id = getattr(session, "active_robot_id", None) if session is not None else None
        is_csp = session is not None and getattr(session, "last_allocation", None) is not None
        prev_robots = getattr(session, "prev_robot_positions", {}) if session is not None else {}
        ease_out = not getattr(session, "is_playing", False) if session is not None else False
        pulse = int(2 * math.sin(anim_time * 4.5))

        for idx, robot in enumerate(env.robots.values()):
            x, y = self._lerp_pixel(
                prev_robots.get(robot.robot_id), robot.position, interp, ease_out=ease_out
            )
            cx = x + cs // 2
            cy = y + cs // 2
            radius = max(6, int(cs * 0.38))
            is_active = robot.robot_id == active_id

            # Bóng đổ mềm dưới gầm robot
            pygame.draw.circle(surface, (148, 163, 184), (cx + 1, cy + 3), radius)

            # Vòng sáng phát xung quanh robot đang điều khiển
            if is_active:
                pygame.draw.circle(
                    surface, ROBOT_ACTIVE_RING, (cx, cy), radius + 3 + max(0, pulse), width=2
                )

            fill_color = (
                CSP_PALETTE[idx % len(CSP_PALETTE)]
                if is_csp
                else (ROBOT_COLOR if is_active else ROBOT_SECONDARY_COLOR)
            )
            pygame.draw.circle(surface, fill_color, (cx, cy), radius)
            pygame.draw.circle(surface, TEXT_LIGHT_COLOR, (cx, cy), radius, width=2)

            # Dome cảm biến tối ở tâm + 2 đèn LED xanh xoay theo hướng di chuyển
            if cs >= 22:
                dome_r = max(3, int(radius * 0.58))
                pygame.draw.circle(surface, ROBOT_DOME_COLOR, (cx, cy), dome_r)

                prev_p = prev_robots.get(robot.robot_id)
                if prev_p is not None and prev_p != robot.position:
                    dr = robot.position[0] - prev_p[0]
                    dc = robot.position[1] - prev_p[1]
                    if abs(dr) + abs(dc) == 1:
                        self._robot_headings[robot.robot_id] = (dr, dc)
                hr, hc = self._robot_headings.get(robot.robot_id, (-1, 0))
                fwd = max(3, radius - max(3, cs // 10))
                side = max(2, radius // 3)
                # Vector pháp tuyến (vuông góc hướng đi) để đặt 2 đèn pha đối xứng
                pr, pc = -hc, hr
                led1 = (round(cx + hc * fwd + pc * side), round(cy + hr * fwd + pr * side))
                led2 = (round(cx + hc * fwd - pc * side), round(cy + hr * fwd - pr * side))
                pygame.draw.circle(surface, ROBOT_LED_COLOR, led1, 2)
                pygame.draw.circle(surface, ROBOT_LED_COLOR, led2, 2)

                txt = self.font_small.render(robot.robot_id, True, TEXT_LIGHT_COLOR)
                surface.blit(txt, txt.get_rect(center=(cx, cy)))

            # Thanh pin mini ngay dưới thân robot khi kích thước ô đủ lớn
            if cs >= 26:
                bw = max(14, int(cs * 0.68))
                bh = 4
                bx = cx - bw // 2
                by = y + cs - bh - 1
                ratio = max(0.0, min(1.0, robot.battery / max(1.0, robot.max_battery)))
                b_col = (
                    BATTERY_HIGH_COLOR
                    if ratio > 0.5
                    else (BATTERY_MID_COLOR if ratio > 0.2 else BATTERY_LOW_COLOR)
                )
                pygame.draw.rect(surface, BAR_BG_COLOR, (bx, by, bw, bh), border_radius=2)
                if int(bw * ratio) > 0:
                    pygame.draw.rect(surface, b_col, (bx, by, int(bw * ratio), bh), border_radius=2)

    def _draw_sensor_range(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        session: Optional[Any],
        anim_time: float,
        interp: float = 1.0,
    ) -> None:
        if session is None or getattr(session, "selected_algorithm", "") != "Partially-Observable":
            return
        robot = session.active_robot
        if robot is None:
            return
        cs = self.cell_size
        prev_robots = getattr(session, "prev_robot_positions", {})
        ease_out = not getattr(session, "is_playing", False)
        x, y = self._lerp_pixel(
            prev_robots.get(robot.robot_id), robot.position, interp, ease_out=ease_out
        )
        cx = x + cs // 2
        cy = y + cs // 2
        r_px = int((robot.sensor_radius + 0.5) * cs)
        pygame.draw.circle(surface, SENSOR_RING_COLOR, (cx, cy), r_px, width=2)
        # Vòng radar quét nhẹ bên trong
        scan_r = max(4, int(((anim_time * 0.5) % 1.0) * r_px))
        pygame.draw.circle(surface, ROBOT_LED_COLOR, (cx, cy), scan_r, width=1)

    def _draw_target_marker(
        self, surface: pygame.Surface, session: Optional[Any], anim_time: float
    ) -> None:
        """Vẽ tâm ngắm (reticle) 4 góc quanh ô mục tiêu đang chọn."""
        if session is None:
            return
        target = getattr(session, "selected_target", None)
        if target is None:
            return
        x, y = self.grid_to_pixel(target)
        pad = 2 + int(abs(math.sin(anim_time * 4.0)) * 2)
        rect = pygame.Rect(x + pad, y + pad, max(4, self.cell_size - 2 * pad), max(4, self.cell_size - 2 * pad))
        pygame.draw.rect(surface, TARGET_HIGHLIGHT_COLOR, rect, width=3, border_radius=5)

    def _draw_empty_map_placeholder(self, surface: pygame.Surface) -> None:
        msg = self.font_heading.render(
            "Không có bản đồ hợp lệ để hiển thị.", True, TEXT_SECONDARY_COLOR
        )
        surface.blit(
            msg, msg.get_rect(center=(self.map_viewport_width // 2, self.map_viewport_height // 2))
        )

    def _status_colors(self, status: str) -> Tuple[Tuple[int, int, int], Tuple[int, int, int]]:
        """Chọn màu nền/chữ cho Status Pill dựa trên trạng thái hiện tại."""
        s = status.lower()
        if any(k in s for k in ("error", "no path", "infeasible", "deadlock", "battery", "unreachable")):
            return STATUS_ERR_BG, STATUS_ERR_FG
        if any(k in s for k in ("running", "stepping", "exploring")):
            return STATUS_RUN_BG, STATUS_RUN_FG
        if any(k in s for k in ("paused", "waiting")):
            return STATUS_WARN_BG, STATUS_WARN_FG
        return STATUS_OK_BG, STATUS_OK_FG

    def _draw_sidebar(
        self,
        surface: pygame.Surface,
        env: Optional[ResidentialEnvironment],
        session: Optional[Any],
        buttons: List[Button],
        inputs: Optional[List[Any]] = None,
    ) -> None:
        """Vẽ Dark Command Sidebar HUD bên phải."""
        sx = self.map_viewport_width
        pygame.draw.rect(
            surface, SIDEBAR_BG_COLOR, pygame.Rect(sx, 0, self.sidebar_width, self.window_height)
        )
        pygame.draw.line(surface, PANEL_BORDER_COLOR, (sx, 0), (sx, self.window_height), 2)

        pad_x = 18 if self.is_large_ui else 14
        px = sx + pad_x
        pw = self.sidebar_width - 2 * pad_x
        y = 14 if self.is_large_ui else 8

        # Header + Status Pill
        title = self.font_title.render("T6 WASTE ROBOT AI", True, TEXT_PRIMARY_COLOR)
        surface.blit(title, (px, y))

        status = getattr(session, "status_message", "Ready") if session is not None else "Ready"
        short_status_map = {
            "Stepping (Partially-Observable)": "Stepping (PO)",
            "Stepping (Online-Replanning)": "Stepping (Online)",
            "Stepping (Simulated Annealing)": "Stepping (SA)",
            "Stepping (Hill-Climbing)": "Stepping (HC)",
            "Stepping (Alpha-Beta)": "Stepping (AB)",
            "Stepping (Expectimax)": "Stepping (Exp)",
        }
        disp_status = short_status_map.get(status, status)
        pill_bg, pill_fg = self._status_colors(status)
        st_surf = self.font_small.render(disp_status, True, pill_fg)
        max_pill_w = max(60, pw - title.get_width() - 8)
        pill_w = min(max_pill_w, st_surf.get_width() + 18)
        pill_h = 26 if self.is_large_ui else 20
        pill_rect = pygame.Rect(px + pw - pill_w, y + 2, pill_w, pill_h)
        pygame.draw.rect(surface, pill_bg, pill_rect, border_radius=pill_h // 2)
        surface.blit(st_surf, st_surf.get_rect(center=pill_rect.center))
        y += 34 if self.is_large_ui else 24

        # 1. Thẻ Map & Algorithm
        map_name = session.current_map_name if session is not None else "N/A"
        map_dim = f"{env.rows}x{env.cols}" if env is not None else "--"
        map_idx = ""
        if (
            session is not None
            and getattr(session, "map_paths", None)
            and getattr(session, "custom_map_name", None) is None
        ):
            map_idx = f" ({session.current_map_index + 1}/{len(session.map_paths)})"
        algo = getattr(session, "selected_algorithm", "A*") if session is not None else "--"
        speed = getattr(session, "steps_per_second", 8) if session is not None else 8

        card1_h = 52 if self.is_large_ui else 38
        card1 = pygame.Rect(px, y, pw, card1_h)
        pygame.draw.rect(surface, PANEL_BG_COLOR, card1, border_radius=8)
        pygame.draw.rect(surface, PANEL_BORDER_COLOR, card1, width=1, border_radius=8)
        surface.blit(
            self.font_body.render(f"Map: {map_name}{map_idx}  •  {map_dim}", True, TEXT_PRIMARY_COLOR),
            (px + 12, y + (7 if self.is_large_ui else 4)),
        )
        surface.blit(
            self.font_small.render(f"Mode: {algo}   |   Speed: {speed} step/s", True, TEXT_MUTED_COLOR),
            (px + 12, y + (28 if self.is_large_ui else 20)),
        )
        y += card1_h + (8 if self.is_large_ui else 5)

        # 2. Thẻ Active Robot Telemetry (kèm tiến độ rác đã gom X/Y)
        robot = session.active_robot if session is not None else None
        y = self._draw_robot_card(surface, px, y, pw, robot, env)
        y += 8 if self.is_large_ui else 5

        # 3. Lưới 2x2 Live Metrics Tiles
        y = self._draw_metrics_grid(surface, px, y, pw, session)

        # 4. Tiêu đề 6 nhóm thuật toán + từng nhãn nhóm rõ ràng
        head_off = 20 if self.is_large_ui else 15
        algo_head = self.font_heading.render("AI ALGORITHMS (6 GROUPS)", True, TEXT_MUTED_COLOR)
        surface.blit(algo_head, (px, self.ALGO_BUTTONS_Y - head_off))

        for grp_idx, grp_title in enumerate(ALGORITHM_GROUP_TITLES):
            gy = self.ALGO_BUTTONS_Y + grp_idx * self.algo_group_stride
            accent = GROUP_ACCENTS[grp_idx % len(GROUP_ACCENTS)]
            dot_y = gy + (9 if self.is_large_ui else 7)
            pygame.draw.circle(surface, accent, (px + 4, dot_y), 4 if self.is_large_ui else 3)
            g_surf = self.font_small.render(grp_title, True, TEXT_SECONDARY_COLOR)
            surface.blit(g_surf, (px + 14, gy))
            line_x = px + 20 + g_surf.get_width()
            if line_x < px + pw - 4:
                pygame.draw.line(surface, PANEL_BORDER_COLOR, (line_x, dot_y), (px + pw, dot_y), 1)

        # 5. Tiêu đề nút điều khiển
        ctrl_head = self.font_heading.render("SIMULATION CONTROLS", True, TEXT_MUTED_COLOR)
        surface.blit(ctrl_head, (px, self.PLAYBACK_BUTTONS_Y - head_off))

        for btn in buttons:
            btn.draw(surface, self.font_btn)

        for inp in inputs or []:
            inp.draw(surface, self.font_btn)

        # 6. Chú thích màu gọn bên dưới
        self._draw_legend(surface, px, self.legend_y, pw)

    def _draw_robot_card(
        self,
        surface: pygame.Surface,
        x: int,
        y: int,
        w: int,
        robot: Optional[Any],
        env: Optional[ResidentialEnvironment] = None,
    ) -> int:
        h = 112 if self.is_large_ui else 82
        rect = pygame.Rect(x, y, w, h)
        pygame.draw.rect(surface, PANEL_BG_COLOR, rect, border_radius=8)
        pygame.draw.rect(surface, PANEL_BORDER_COLOR, rect, width=1, border_radius=8)

        surface.blit(
            self.font_heading.render("ACTIVE ROBOT TELEMETRY", True, TEXT_MUTED_COLOR),
            (x + 12, y + (7 if self.is_large_ui else 4)),
        )
        if env is not None:
            collected = sum(1 for t in env.trash_nodes.values() if t.collected)
            total_t = len(env.trash_nodes)
            badge_col = STATUS_OK_FG if collected == total_t and total_t > 0 else TRASH_COLOR
            t_surf = self.font_heading.render(f"Trash {collected}/{total_t}", True, badge_col)
            surface.blit(t_surf, (x + w - t_surf.get_width() - 12, y + (7 if self.is_large_ui else 4)))

        if robot is None:
            surface.blit(
                self.font_body.render("No robot on map", True, TEXT_MUTED_COLOR), (x + 12, y + 32)
            )
            return y + h

        pos_txt = self.font_body.render(
            f"{robot.robot_id}  •  Pos {robot.position}  •  Sensor R={robot.sensor_radius}",
            True,
            TEXT_PRIMARY_COLOR,
        )
        surface.blit(pos_txt, (x + 12, y + (27 if self.is_large_ui else 19)))

        bat_ratio = max(0.0, min(1.0, robot.battery / max(1.0, robot.max_battery)))
        bat_color = (
            BATTERY_HIGH_COLOR
            if bat_ratio > 0.5
            else (BATTERY_MID_COLOR if bat_ratio > 0.2 else BATTERY_LOW_COLOR)
        )
        self._draw_progress_bar(
            surface,
            x + 12,
            y + (50 if self.is_large_ui else 36),
            w - 24,
            "Battery",
            f"{robot.battery:.0f}/{robot.max_battery:.0f}",
            bat_ratio,
            bat_color,
        )

        load_ratio = max(0.0, min(1.0, robot.current_load / max(1.0, robot.max_capacity)))
        self._draw_progress_bar(
            surface,
            x + 12,
            y + (81 if self.is_large_ui else 59),
            w - 24,
            "Trash Load",
            f"{robot.current_load:.1f}/{robot.max_capacity:.1f}",
            load_ratio,
            LOAD_BAR_COLOR,
        )
        return y + h

    def _draw_progress_bar(
        self,
        surface: pygame.Surface,
        x: int,
        y: int,
        w: int,
        title: str,
        value_str: str,
        ratio: float,
        fill_color: Tuple[int, int, int],
    ) -> None:
        surface.blit(self.font_small.render(title, True, TEXT_SECONDARY_COLOR), (x, y))
        val_surf = self.font_small.render(value_str, True, TEXT_PRIMARY_COLOR)
        surface.blit(val_surf, (x + w - val_surf.get_width(), y))

        bar_y = y + (18 if self.is_large_ui else 13)
        bar_h = 9 if self.is_large_ui else 6
        bar_rect = pygame.Rect(x, bar_y, w, bar_h)
        pygame.draw.rect(surface, BAR_BG_COLOR, bar_rect, border_radius=4)
        fill_w = int(w * ratio)
        if fill_w > 0:
            pygame.draw.rect(
                surface, fill_color, pygame.Rect(x, bar_y, fill_w, bar_h), border_radius=4
            )

    def _draw_metrics_grid(
        self, surface: pygame.Surface, x: int, y: int, w: int, session: Optional[Any]
    ) -> int:
        """Vẽ 4 ô thông số trực quan dạng lưới 2x2."""
        dist = getattr(session, "total_distance", 0.0) if session else 0.0
        alloc = getattr(session, "last_allocation", None) if session else None
        opt = getattr(session, "last_optimization", None) if session else None
        res = getattr(session, "last_result", None) if session else None

        if alloc is not None:
            assigned_cnt = sum(len(v) for v in alloc.assignments.values())
            tiles = [
                ("FEASIBLE", "YES" if alloc.feasible else "NO"),
                ("BACKTRACKS", str(alloc.backtracks)),
                ("ASSIGNED", f"{assigned_cnt} trash"),
                ("RUNTIME", f"{alloc.runtime_ms:.2f} ms"),
            ]
        elif opt is not None:
            cost_s = f"{opt.total_cost:.1f}" if opt.total_cost < float("inf") else "inf"
            tiles = [
                ("TOUR COST", cost_s),
                ("ITERATIONS", str(opt.iterations)),
                ("DISTANCE", f"{dist:.1f}"),
                ("RUNTIME", f"{opt.runtime_ms:.2f} ms"),
            ]
        elif res is not None:
            cost_s = f"{res.path_cost:.1f}" if res.found else "--"
            tiles = [
                ("PATH COST", cost_s),
                ("EXPANDED", str(res.nodes_expanded)),
                ("DISTANCE", f"{dist:.1f}"),
                ("RUNTIME", f"{res.runtime_ms:.2f} ms"),
            ]
        else:
            trail_n = max(0, len(getattr(session, "traveled_path", [])) - 1) if session else 0
            tiles = [
                ("STEPS", str(trail_n)),
                ("DISTANCE", f"{dist:.1f}"),
                ("MODE", "LIVE"),
                ("DEPTH", "3"),
            ]

        gap = 8 if self.is_large_ui else 4
        tw = (w - gap) // 2
        th = 48 if self.is_large_ui else 36
        for idx, (label, val) in enumerate(tiles):
            col = idx % 2
            row = idx // 2
            tx = x + col * (tw + gap)
            ty = y + row * (th + gap)
            rect = pygame.Rect(tx, ty, tw, th)
            pygame.draw.rect(surface, PANEL_INNER_COLOR, rect, border_radius=7)
            pygame.draw.rect(surface, PANEL_BORDER_COLOR, rect, width=1, border_radius=7)
            # Dải màu accent mảnh ở cạnh trên từng ô metric
            accent = METRIC_ACCENTS[idx % len(METRIC_ACCENTS)]
            pygame.draw.rect(surface, accent, pygame.Rect(tx + 6, ty + 1, tw - 12, 2), border_radius=1)
            surface.blit(self.font_small.render(label, True, TEXT_MUTED_COLOR), (tx + 10, ty + 5))
            surface.blit(
                self.font_metric.render(val, True, TEXT_PRIMARY_COLOR),
                (tx + 10, ty + (21 if self.is_large_ui else 16)),
            )

        return y + 2 * th + gap

    def _draw_legend(self, surface: pygame.Surface, x: int, y: int, w: int) -> None:
        surface.blit(self.font_heading.render("MAP LEGEND", True, TEXT_MUTED_COLOR), (x, y))
        y += 22 if self.is_large_ui else 15

        items = [
            (CELL_EMPTY_COLOR, "Road (1)"),
            (HOUSE_ROOFS[0], "House / Wall"),
            (CELL_RESTRICTED_COLOR, "Hazard (5)"),
            (CELL_DUMP_COLOR, "Dump (D)"),
            (CELL_CHARGE_COLOR, "Charge"),
            (TRASH_COLOR, "Trash Bin"),
            (ROBOT_COLOR, "Robot"),
            (OBSTACLE_COLOR, "Obstacle"),
            (VISITED_COLOR, "Explored"),
            (PATH_COLOR, "Path"),
            (FOG_COLOR, "Fog (PO)"),
            (TARGET_HIGHLIGHT_COLOR, "Target"),
        ]

        col_w = w // 2
        row_h = self.legend_row_h
        sw_sz = 12 if self.is_large_ui else 10
        for idx, (color, label) in enumerate(items):
            col = idx % 2
            row = idx // 2
            ix = x + col * col_w
            iy = y + row * row_h
            swatch = pygame.Rect(ix, iy + 3, sw_sz, sw_sz)
            pygame.draw.rect(surface, color, swatch, border_radius=3)
            pygame.draw.rect(surface, PANEL_BORDER_COLOR, swatch, width=1, border_radius=3)
            surface.blit(
                self.font_small.render(label, True, TEXT_SECONDARY_COLOR),
                (ix + sw_sz + 6, iy),
            )

    def _draw_mission_banner(
        self,
        surface: pygame.Surface,
        env: ResidentialEnvironment,
        session: Optional[Any],
    ) -> None:
        """Hiển thị dải thông báo gọn bán trong suốt khi kết thúc ca hoặc gặp sự cố."""
        if session is None:
            return
        status = getattr(session, "status_message", "")
        if status not in (
            "Mission Complete",
            "Completed",
            "Out of Battery",
            "Deadlock Detected",
            "No Path Found",
        ):
            return

        collected = sum(1 for t in env.trash_nodes.values() if t.collected)
        total_t = len(env.trash_nodes)
        dist = getattr(session, "total_distance", 0.0)
        bg, fg = self._status_colors(status)

        bw = min(self.map_viewport_width - 60, 480)
        bh = 44
        bx = (self.map_viewport_width - bw) // 2
        by = self.window_height - bh - 18

        overlay = pygame.Surface((bw, bh), pygame.SRCALPHA)
        overlay.fill((bg[0], bg[1], bg[2], 230))
        surface.blit(overlay, (bx, by))
        pygame.draw.rect(surface, fg, pygame.Rect(bx, by, bw, bh), width=2, border_radius=10)

        line1 = self.font_metric.render(status.upper(), True, fg)
        line2 = self.font_small.render(
            f"Trash: {collected}/{total_t}   •   Distance: {dist:.1f}   •   Space / R to replay",
            True,
            TEXT_PRIMARY_COLOR,
        )
        surface.blit(line1, line1.get_rect(center=(bx + bw // 2, by + 14)))
        surface.blit(line2, line2.get_rect(center=(bx + bw // 2, by + 31)))

    def _draw_error_banner(self, surface: pygame.Surface, message: str) -> None:
        banner_rect = pygame.Rect(16, 12, self.map_viewport_width - 32, 34)
        pygame.draw.rect(surface, ERROR_BG_COLOR, banner_rect, border_radius=6)
        pygame.draw.rect(surface, ERROR_BORDER_COLOR, banner_rect, width=1, border_radius=6)
        txt = self.font_body.render(f"Error: {message}", True, ERROR_TEXT_COLOR)
        surface.blit(txt, (banner_rect.x + 10, banner_rect.y + 8))
