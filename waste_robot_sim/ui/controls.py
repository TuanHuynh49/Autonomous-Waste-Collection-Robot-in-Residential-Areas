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
) -> List[Button]:
    """Tạo lưới 2 cột gồm đủ 12 nút chọn thuật toán có dải màu theo 6 nhóm."""
    gap_x = 6
    gap_y = 4
    half_w = (width - gap_x) // 2
    btn_h = 24

    buttons: List[Button] = []
    for idx, (algo_name, label, shortcut, grp) in enumerate(ALGORITHM_BUTTON_SPECS):
        row = idx // 2
        col = idx % 2
        bx = x + col * (half_w + gap_x)
        by = y + row * (btn_h + gap_y)
        buttons.append(
            Button(
                rect=(bx, by, half_w, btn_h),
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
) -> List[Button]:
    """Tạo nhóm nút điều khiển mô phỏng cho sidebar."""
    gap_x = 6
    gap_y = 5
    half_w = (width - gap_x) // 2
    btn_h = 26

    row1_y = y
    row2_y = y + btn_h + gap_y
    row3_y = y + 2 * (btn_h + gap_y)

    return [
        Button((x, row1_y, half_w, btn_h), "Start/Pause", on_toggle_play, shortcut="Spc", tag="PLAY"),
        Button((x + half_w + gap_x, row1_y, half_w, btn_h), "Step", on_step, shortcut="->", tag="STEP"),
        Button((x, row2_y, half_w, btn_h), "Reset", on_reset, shortcut="R", tag="RESET"),
        Button((x + half_w + gap_x, row2_y, half_w, btn_h), "Next Map", on_next_map, shortcut="M", tag="MAP"),
        Button((x, row3_y, half_w, btn_h), "Speed -", on_speed_down, shortcut="-", tag="SPEED_DOWN"),
        Button((x + half_w + gap_x, row3_y, half_w, btn_h), "Speed +", on_speed_up, shortcut="+", tag="SPEED_UP"),
    ]
