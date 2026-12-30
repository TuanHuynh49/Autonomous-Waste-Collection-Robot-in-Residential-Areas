"""
Quản lý nút bấm sidebar hiện đại & ánh xạ phím tắt trên giao diện Pygame.
Người phụ trách: [Thành viên B - Duy]
"""

from typing import Callable, List, Optional, Tuple

import pygame

from ui.colors import (
    BUTTON_ACTIVE_BORDER,
    BUTTON_ACTIVE_COLOR,
    BUTTON_ACTIVE_TEXT_COLOR,
    BUTTON_BG_COLOR,
    BUTTON_BORDER_COLOR,
    BUTTON_HOVER_COLOR,
    BUTTON_TEXT_COLOR,
    GROUP_ACCENTS,
    SHORTCUT_BG_COLOR,
    TEXT_MUTED_COLOR,
)

# Tên hiển thị rõ ràng cho 6 nhóm thuật toán trên sidebar
ALGORITHM_GROUP_TITLES: List[str] = [
    "1. Uninformed Search",
    "2. Informed Search",
    "3. Local Search",
    "4. Constraint Satisfaction (CSP)",
    "5. Complex Environment",
    "6. Adversarial Search",
]

ALGO_GROUP_LABEL_HEIGHT = 14
ALGO_BUTTON_HEIGHT = 22
ALGO_GROUP_STRIDE = 40  # 14 (tiêu đề nhóm) + 22 (nút) + 4 (khoảng cách)

# Danh sách 12 thuật toán thuộc đủ 6 nhóm: (key_name, label_hien_thi, phim_tat, group_idx)
ALGORITHM_BUTTON_SPECS: List[Tuple[str, str, str, int]] = [
    ("BFS", "BFS", "1", 0),
    ("DFS", "DFS", "2", 0),
    ("Greedy", "Greedy", "3", 1),
    ("A*", "A* Search", "4", 1),
    ("Hill-Climbing", "Hill-Climb", "5", 2),
    ("Simulated Annealing", "Sim-Anneal", "6", 2),
    ("CSP-Backtracking", "Backtrack", "7", 3),
    ("CSP-ForwardChecking", "Fwd-Check", "8", 3),
    ("Online-Replanning", "Online Plan", "9", 4),
    ("Partially-Observable", "Part-Obs", "0", 4),
    ("Alpha-Beta", "Alpha-Beta", "A", 5),
    ("Expectimax", "Expectimax", "E", 5),
]


class Button:
    """Nút bấm hiện đại có dải màu nhóm, badge phím tắt và hiệu ứng hover/active."""

    def __init__(
        self,
        rect: Tuple[int, int, int, int],
        label: str,
        callback: Callable[[], None],
        shortcut: Optional[str] = None,
        active: bool = False,
        enabled: bool = True,
        tag: Optional[str] = None,
        accent_color: Optional[Tuple[int, int, int]] = None,
    ) -> None:
        self.rect = pygame.Rect(rect)
        self.label = label
        self.callback = callback
        self.shortcut = shortcut
        self.active = active
        self.enabled = enabled
        self.tag = tag
        self.accent_color = accent_color
        self.hover = False

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Xử lý sự kiện chuột; trả về True nếu nút được click."""
        if not self.enabled:
            self.hover = False
            return False

        if event.type == pygame.MOUSEMOTION:
            self.hover = self.rect.collidepoint(event.pos)
            return False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback()
                return True
        return False

    def draw(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
        """Vẽ nút bấm với viền bo tròn, dải màu nhóm và badge phím tắt."""
        if self.active:
            bg_color = BUTTON_ACTIVE_COLOR
            border_color = BUTTON_ACTIVE_BORDER
            text_color = BUTTON_ACTIVE_TEXT_COLOR
        elif self.hover and self.enabled:
            bg_color = BUTTON_HOVER_COLOR
            border_color = BUTTON_ACTIVE_BORDER
            text_color = BUTTON_ACTIVE_TEXT_COLOR
        else:
            bg_color = BUTTON_BG_COLOR
            border_color = BUTTON_BORDER_COLOR
            text_color = BUTTON_TEXT_COLOR if self.enabled else TEXT_MUTED_COLOR

        pygame.draw.rect(surface, bg_color, self.rect, border_radius=6)
        pygame.draw.rect(surface, border_color, self.rect, width=1, border_radius=6)

        # Dải màu phân biệt nhóm ở mép trái nút
        left_pad = 8
        if self.accent_color is not None:
            bar_rect = pygame.Rect(self.rect.x + 3, self.rect.y + 4, 3, self.rect.height - 8)
            pygame.draw.rect(surface, self.accent_color, bar_rect, border_radius=2)
            left_pad = 11

        if self.shortcut:
            # Nhãn bên trái, badge phím tắt bên phải
            lbl_surf = font.render(self.label, True, text_color)
            lbl_rect = lbl_surf.get_rect(midleft=(self.rect.x + left_pad, self.rect.centery))
            surface.blit(lbl_surf, lbl_rect)

            sc_surf = font.render(self.shortcut, True, TEXT_MUTED_COLOR if not self.active else BUTTON_ACTIVE_TEXT_COLOR)
            badge_w = max(18, sc_surf.get_width() + 8)
            badge_h = self.rect.height - 8
            badge_rect = pygame.Rect(
                self.rect.right - badge_w - 4,
                self.rect.y + 4,
                badge_w,
                badge_h,
            )
            badge_bg = (29, 78, 216) if self.active else SHORTCUT_BG_COLOR
            pygame.draw.rect(surface, badge_bg, badge_rect, border_radius=4)
            surface.blit(sc_surf, sc_surf.get_rect(center=badge_rect.center))
        else:
            lbl_surf = font.render(self.label, True, text_color)
            surface.blit(lbl_surf, lbl_surf.get_rect(center=self.rect.center))


def build_algorithm_buttons(
    x: int,
    y: int,
    width: int,
    on_select_algorithm: Callable[[str], None],
    btn_height: int = ALGO_BUTTON_HEIGHT,
    group_stride: int = ALGO_GROUP_STRIDE,
    group_label_height: int = ALGO_GROUP_LABEL_HEIGHT,
) -> List[Button]:
    """Tạo lưới 2 cột gồm đủ 12 nút chọn thuật toán chia rõ thành 6 nhóm có tiêu đề."""
    gap_x = 8 if width >= 380 else 6
    half_w = (width - gap_x) // 2

    buttons: List[Button] = []
    for idx, (algo_name, label, shortcut, grp) in enumerate(ALGORITHM_BUTTON_SPECS):
        col = idx % 2
        bx = x + col * (half_w + gap_x)
        by = y + grp * group_stride + group_label_height
        buttons.append(
            Button(
                rect=(bx, by, half_w, btn_height),
                label=label,
                callback=lambda name=algo_name: on_select_algorithm(name),
                shortcut=shortcut,
                tag=algo_name,
                accent_color=GROUP_ACCENTS[grp % len(GROUP_ACCENTS)],
            )
        )
    return buttons


def build_playback_buttons(
    x: int,
    y: int,
    width: int,
    on_toggle_play: Callable[[], None],
    on_step: Callable[[], None],
    on_reset: Callable[[], None],
    on_next_map: Callable[[], None],
    on_speed_down: Callable[[], None],
    on_speed_up: Callable[[], None],
    on_random_map: Optional[Callable[[], None]] = None,
    on_toggle_fullscreen: Optional[Callable[[], None]] = None,
    btn_height: int = 24,
    gap_y: int = 5,
) -> List[Button]:
    """Tạo nhóm nút điều khiển mô phỏng cho sidebar (hỗ trợ Random Map & Fullscreen)."""
    gap_x = 8 if width >= 380 else 6
    half_w = (width - gap_x) // 2

    row1_y = y
    row2_y = y + btn_height + gap_y
    row3_y = y + 2 * (btn_height + gap_y)
    row4_y = y + 3 * (btn_height + gap_y)

    buttons = [
        Button((x, row1_y, half_w, btn_height), "Start", on_toggle_play, shortcut="Spc", tag="PLAY"),
        Button((x + half_w + gap_x, row1_y, half_w, btn_height), "Step", on_step, shortcut="->", tag="STEP"),
        Button((x, row2_y, half_w, btn_height), "Reset", on_reset, shortcut="R", tag="RESET"),
        Button((x + half_w + gap_x, row2_y, half_w, btn_height), "Next Map", on_next_map, shortcut="M", tag="MAP"),
    ]

    if on_random_map is not None or on_toggle_fullscreen is not None:
        buttons.append(
            Button(
                (x, row3_y, half_w, btn_height),
                "Random Map",
                on_random_map if on_random_map is not None else on_next_map,
                shortcut="G",
                tag="RANDOM_MAP",
            )
        )
        buttons.append(
            Button(
                (x + half_w + gap_x, row3_y, half_w, btn_height),
                "Fullscreen",
                on_toggle_fullscreen if on_toggle_fullscreen is not None else (lambda: None),
                shortcut="F11",
                tag="FULLSCREEN",
            )
        )
        speed_y = row4_y
    else:
        speed_y = row3_y

    buttons.append(Button((x, speed_y, half_w, btn_height), "Speed -", on_speed_down, shortcut="-", tag="SPEED_DOWN"))
    buttons.append(Button((x + half_w + gap_x, speed_y, half_w, btn_height), "Speed +", on_speed_up, shortcut="+", tag="SPEED_UP"))
    return buttons


class NumberInput:
    """Ô nhập số nguyên (hỗ trợ click gõ trực tiếp từ bàn phím + nút -/+ nhanh)."""

    def __init__(
        self,
        rect: Tuple[int, int, int, int],
        label: str,
        value: int,
        min_val: int,
        max_val: int,
        on_change: Callable[[int], None],
        accent_color: Optional[Tuple[int, int, int]] = None,
    ) -> None:
        self.rect = pygame.Rect(rect)
        self.label = label
        self.value = max(min_val, min(max_val, value))
        self.text = str(self.value)
        self.min_val = min_val
        self.max_val = max_val
        self.on_change = on_change
        self.accent_color = accent_color
        self.focused = False

        # Bố cục nội bộ: [ Label | - | [ box ] | + ]
        h = self.rect.height
        step_w = max(18, h - 4)
        box_w = max(32, int(self.rect.width * 0.24))
        self.plus_rect = pygame.Rect(self.rect.right - step_w - 3, self.rect.y + 3, step_w, h - 6)
        self.box_rect = pygame.Rect(self.plus_rect.left - box_w - 3, self.rect.y + 3, box_w, h - 6)
        self.minus_rect = pygame.Rect(self.box_rect.left - step_w - 3, self.rect.y + 3, step_w, h - 6)

    def set_value(self, value: int) -> None:
        self.value = max(self.min_val, min(self.max_val, value))
        if not self.focused:
            self.text = str(self.value)

    def _commit(self) -> None:
        try:
            parsed = int(self.text) if self.text.strip() else self.min_val
        except ValueError:
            parsed = self.value
        clamped = max(self.min_val, min(self.max_val, parsed))
        self.value = clamped
        self.text = str(clamped)
        self.focused = False
        self.on_change(clamped)

    def handle_event(self, event: pygame.event.Event) -> bool:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.minus_rect.collidepoint(event.pos):
                self.focused = False
                new_v = max(self.min_val, self.value - 1)
                self.value = new_v
                self.text = str(new_v)
                self.on_change(new_v)
                return True
            if self.plus_rect.collidepoint(event.pos):
                self.focused = False
                new_v = min(self.max_val, self.value + 1)
                self.value = new_v
                self.text = str(new_v)
                self.on_change(new_v)
                return True
            if self.box_rect.collidepoint(event.pos) or self.rect.collidepoint(event.pos):
                self.focused = True
                self.text = ""
                return True
            if self.focused:
                self._commit()
            return False

        if event.type == pygame.KEYDOWN and self.focused:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self._commit()
                return True
            if event.key == pygame.K_ESCAPE:
                self.focused = False
                self.text = str(self.value)
                return True
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
                return True
            if event.unicode.isdigit() and len(self.text) < 2:
                self.text += event.unicode
                return True
            return True

        return False

    def draw(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
        pygame.draw.rect(surface, BUTTON_BG_COLOR, self.rect, border_radius=6)
        border_col = BUTTON_ACTIVE_BORDER if self.focused else BUTTON_BORDER_COLOR
        pygame.draw.rect(surface, border_col, self.rect, width=1, border_radius=6)

        left_pad = 8
        if self.accent_color is not None:
            bar = pygame.Rect(self.rect.x + 3, self.rect.y + 4, 3, self.rect.height - 8)
            pygame.draw.rect(surface, self.accent_color, bar, border_radius=2)
            left_pad = 11

        lbl = font.render(self.label, True, BUTTON_TEXT_COLOR)
        surface.blit(lbl, lbl.get_rect(midleft=(self.rect.x + left_pad, self.rect.centery)))

        # Nút - và +
        for r, sym in ((self.minus_rect, "-"), (self.plus_rect, "+")):
            pygame.draw.rect(surface, SHORTCUT_BG_COLOR, r, border_radius=4)
            s = font.render(sym, True, BUTTON_ACTIVE_TEXT_COLOR)
            surface.blit(s, s.get_rect(center=r.center))

        # Ô nhập số ở giữa
        box_bg = (15, 23, 42) if self.focused else SHORTCUT_BG_COLOR
        pygame.draw.rect(surface, box_bg, self.box_rect, border_radius=4)
        pygame.draw.rect(
            surface,
            BUTTON_ACTIVE_BORDER if self.focused else BUTTON_BORDER_COLOR,
            self.box_rect,
            width=1,
            border_radius=4,
        )
        disp = (self.text + "|") if self.focused else str(self.value)
        val_surf = font.render(disp, True, BUTTON_ACTIVE_TEXT_COLOR)
        surface.blit(val_surf, val_surf.get_rect(center=self.box_rect.center))


def build_obstacle_inputs(
    x: int,
    y: int,
    width: int,
    height: int,
    pedestrians: int,
    vehicles: int,
    on_pedestrians_change: Callable[[int], None],
    on_vehicles_change: Callable[[int], None],
) -> List[NumberInput]:
    """Tạo 2 ô nhập số lượng Người đi bộ và Phương tiện nằm ngang nhau."""
    gap_x = 8 if width >= 380 else 6
    half_w = (width - gap_x) // 2
    return [
        NumberInput(
            rect=(x, y, half_w, height),
            label="People",
            value=pedestrians,
            min_val=0,
            max_val=20,
            on_change=on_pedestrians_change,
            accent_color=(244, 63, 94),
        ),
        NumberInput(
            rect=(x + half_w + gap_x, y, half_w, height),
            label="Vehicles",
            value=vehicles,
            min_val=0,
            max_val=20,
            on_change=on_vehicles_change,
            accent_color=(239, 68, 68),
        ),
    ]
