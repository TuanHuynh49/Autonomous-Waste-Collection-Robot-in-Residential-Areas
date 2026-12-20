"""Interface dữ liệu chuẩn dùng chung cho cả 6 nhóm thuật toán AI."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

Position = Tuple[int, int]  # (row, col)


@dataclass
class SearchResult:
    """Kết quả chuẩn trả về từ các thuật toán tìm đường / lập kế hoạch."""

    algorithm: str
    found: bool
    path: List[Position] = field(default_factory=list)
    visited_order: List[Position] = field(default_factory=list)
    path_cost: float = 0.0
    nodes_expanded: int = 0
    runtime_ms: float = 0.0
    metadata: Dict[str, object] = field(default_factory=dict)


@dataclass
class OptimizationResult:
    """Kết quả chuẩn cho Local Search (tối ưu thứ tự ghé thăm điểm rác)."""

    algorithm: str
    visit_order: List[str] = field(default_factory=list)  # Danh sách trash_id
    total_cost: float = 0.0
    iterations: int = 0
    runtime_ms: float = 0.0


@dataclass
class AllocationResult:
    """Kết quả chuẩn cho CSP (phân công nhiệm vụ cho nhiều robot)."""

    algorithm: str
    feasible: bool
    assignments: Dict[str, List[str]] = field(default_factory=dict)  # robot_id -> [trash_id]
    backtracks: int = 0
    runtime_ms: float = 0.0
    reason: Optional[str] = None
