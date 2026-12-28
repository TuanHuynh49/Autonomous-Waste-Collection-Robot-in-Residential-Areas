"""Unit test kiểm tra tải và validate bản đồ khu dân cư (Phase 1 & Phase 2)."""

import json
from pathlib import Path

import pytest

from core.environment import ResidentialEnvironment

MAPS_DIR = Path(__file__).resolve().parent.parent / "maps"


def test_load_sample_map_10x10() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_small_10x10.json")
    assert env.rows == 10
    assert env.cols == 10
    assert len(env.robots) == 2
    assert len(env.trash_nodes) == 5
    assert len(env.dump_stations) == 2
    assert len(env.charge_stations) == 2


def test_load_medium_map_20x20() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_medium_20x20.json")
    assert env.rows == 20
    assert env.cols == 20
    assert len(env.robots) == 3
    assert len(env.trash_nodes) == 8
    assert len(env.dump_stations) == 2
    assert len(env.charge_stations) == 2
    assert len(env.find_cells(2)) > 0  # Có khu vực hạn chế/nguy hiểm


def test_load_large_map_30x30() -> None:
    env = ResidentialEnvironment.from_json(MAPS_DIR / "map_large_30x30.json")
    assert env.rows == 30
    assert env.cols == 30
    assert len(env.robots) == 3
    assert len(env.trash_nodes) == 8
    assert len(env.dump_stations) == 2
    assert len(env.charge_stations) == 2
    assert len(env.find_cells(2)) > 0


def test_reject_non_rectangular_grid(tmp_path: Path) -> None:
    bad_map = tmp_path / "bad_rect.json"
    bad_map.write_text(json.dumps({"grid": [[0, 0], [0]]}), encoding="utf-8")
    with pytest.raises(ValueError, match="rectangular"):
        ResidentialEnvironment.from_json(bad_map)


def test_reject_invalid_cell_code(tmp_path: Path) -> None:
    bad_map = tmp_path / "bad_code.json"
    bad_map.write_text(json.dumps({"grid": [[0, 9], [0, 0]]}), encoding="utf-8")
    with pytest.raises(ValueError, match="Invalid cell code"):
        ResidentialEnvironment.from_json(bad_map)


def test_reject_entity_on_wall(tmp_path: Path) -> None:
    bad_map = tmp_path / "on_wall.json"
    bad_map.write_text(
        json.dumps(
            {
                "grid": [[0, 1], [0, 0]],
                "robots": [{"id": "R1", "pos": [0, 1]}],
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="wall"):
        ResidentialEnvironment.from_json(bad_map)


def test_reject_entity_out_of_bounds(tmp_path: Path) -> None:
    bad_map = tmp_path / "oob.json"
    bad_map.write_text(
        json.dumps(
            {
                "grid": [[0, 0], [0, 0]],
                "trash": [{"id": "T1", "pos": [5, 0]}],
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="out of bounds"):
        ResidentialEnvironment.from_json(bad_map)


def test_reject_missing_and_malformed_json(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        ResidentialEnvironment.from_json(tmp_path / "does_not_exist.json")

    broken = tmp_path / "broken.json"
    broken.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(ValueError, match="Malformed JSON"):
        ResidentialEnvironment.from_json(broken)
