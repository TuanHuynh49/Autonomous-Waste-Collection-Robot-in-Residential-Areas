"""Renderer vẽ bản đồ, robot, đường đi và panel thông số - [Thành viên B]."""

from core.environment import ResidentialEnvironment


class SimulationRenderer:
    """TODO (Ngày 2 & Ngày 9): Cài đặt hàm vẽ bản đồ lưới và HUD bằng Pygame."""

    def __init__(self, cell_size: int = 40) -> None:
        self.cell_size = cell_size

    def render(self, surface, env: ResidentialEnvironment) -> None:
        raise NotImplementedError("TODO: Implement Pygame grid rendering")
