"""
Unit test cho Nhóm 3: Local Search (Hill-Climbing & Simulated Annealing)
Phân công:
- [Thành viên A - Tuấn]: test cho hill_climbing (đã cài đặt)
- [Thành viên B - Duy]:  bổ sung test cho simulated_annealing sau khi cài xong
"""

from pathlib import Path

from algorithms.local_search import hill_climbing, simulated_annealing
from algorithms.local_search.hill_climbing import _route_cost
from core.environment import ResidentialEnvironment

MAPS_DIR = Path(__file__).resolve().parent.parent / "maps"


def test_hill_climbing_visits_all_trash_and_never_worsens() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    # Cố tình truyền thứ tự đảo lộn (xa trước, gần sau) để Hill-Climbing tối ưu
    initial_order = ["T5", "T1", "T4", "T2", "T3"]
    initial_cost = _route_cost(env, env.robots["R1"].position, initial_order, {})

    result = hill_climbing(env, "R1", initial_order)

    assert result.algorithm == "Hill-Climbing"
    assert sorted(result.visit_order) == sorted(initial_order)
    assert len(result.visit_order) == len(initial_order)
    assert result.total_cost <= initial_cost
    assert result.iterations >= 1
    assert result.runtime_ms >= 0.0


def test_hill_climbing_improves_suboptimal_order() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    # R1 ở (0, 1); T1 ở (1, 3) rất gần còn T5 ở (8, 8) rất xa
    bad_order = ["T5", "T1", "T2"]
    initial_cost = _route_cost(env, env.robots["R1"].position, bad_order, {})

    result = hill_climbing(env, "R1", bad_order)
    assert result.total_cost < initial_cost


def test_hill_climbing_empty_and_single_trash() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")

    res_empty = hill_climbing(env, "R1", [])
    assert res_empty.visit_order == []
    assert res_empty.total_cost == 0.0

    res_single = hill_climbing(env, "R1", ["T1"])
    assert res_single.visit_order == ["T1"]
    assert res_single.total_cost > 0.0


# === [Thành viên B - Duy] Unit tests cho Simulated Annealing ===


def test_simulated_annealing_visits_all_trash_and_improves_order() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    initial_order = ["T5", "T1", "T4", "T2", "T3"]
    initial_cost = _route_cost(env, env.robots["R1"].position, initial_order, {})

    res_sa = simulated_annealing(env, "R1", initial_order)
    res_hc = hill_climbing(env, "R1", initial_order)

    assert res_sa.algorithm == "Simulated Annealing"
    assert sorted(res_sa.visit_order) == sorted(initial_order)
    assert len(res_sa.visit_order) == len(initial_order)
    assert res_sa.total_cost < initial_cost
    # Simulated Annealing phải đạt chi phí tốt bằng hoặc tốt hơn Hill-Climbing trên bản đồ mẫu
    assert res_sa.total_cost <= res_hc.total_cost + 1e-6
    assert res_sa.iterations > 0
    assert res_sa.runtime_ms >= 0.0


def test_simulated_annealing_empty_and_single_trash() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")

    res_empty = simulated_annealing(env, "R1", [])
    assert res_empty.visit_order == []
    assert res_empty.total_cost == 0.0

    res_single = simulated_annealing(env, "R1", ["T1"])
    assert res_single.visit_order == ["T1"]
    assert res_single.total_cost > 0.0
