# Quickstart Validation Guide: Pathfinding & Interactive Map Visualizer

**Feature**: `001-pathfinding-and-visualizer`  
**Date**: 2026-12-20

## 1. Prerequisites & Environment Setup

From the repository root (`D:\nam 3\Artificial Intelligence\Project`):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Verify installation:

```powershell
python --version
pytest --version
python -c "import pygame; print(pygame.__version__)"
```

## 2. Automated Verification (Headless Unit Tests)

Run the full unit test suite covering map loading, BFS, DFS, UCS, Greedy Best-First, A\*, and edge cases:

```powershell
pytest -v
```

Expected outcomes:
- All tests in `tests/test_environment.py`, `tests/test_uninformed.py`, and `tests/test_informed.py` pass.
- On restricted-zone test maps, `A*` and `UCS` return identical minimal `path_cost`, while `BFS` returns minimal step count.
- Unreachable-target and `start == goal` tests terminate cleanly without error.
- Single-target queries on `20x20` maps complete in `< 100 ms`.

## 3. Interactive Visual Verification (Pygame App)

Launch the simulator:

```powershell
python waste_robot_sim/main.py
```

Manual walkthrough checklist (under 2 minutes):
1. Confirm the `10x10` map renders with distinct colors for roads, walls, restricted zones, dump stations, charging stations, trash points, and robots.
2. Press `1` (BFS), `2` (DFS), `3` (UCS), `4` (Greedy), `5` (A\*) — observe explored cells, final path, and updated metrics (`Path Cost`, `Nodes Expanded`, `Runtime`) in the sidebar.
3. Press `Space` to play robot animation, `Space` again to pause, `Right` to advance 1 step, and `R` to reset.
4. Click another passable cell on the grid to change the target and confirm the path recalculates immediately.
5. Press `M` (or click `Next Map`) to switch to `map_medium_20x20.json` and repeat an A\* vs BFS comparison.
