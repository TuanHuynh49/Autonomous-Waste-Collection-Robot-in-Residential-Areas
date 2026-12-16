"""Unit test kiểm tra khung môi trường mẫu."""

from pathlib import Path

from core.environment import ResidentialEnvironment


def test_load_sample_map() -> None:
    map_path = Path(__file__).resolve().parent.parent / "maps" / "map_small_10x10.json"
    env = ResidentialEnvironment.from_json(map_path)
    assert env.rows == 10
    assert env.cols == 10
    assert len(env.robots) == 2
    assert len(env.trash_nodes) == 5
    assert len(env.dump_stations) == 2
    assert len(env.charge_stations) == 2
