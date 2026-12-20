# Interface Contracts: Pathfinding & Visualizer

**Feature**: `001-pathfinding-and-visualizer`  
**Date**: 2026-12-20

## 1. Search Algorithm Function Contracts

All five algorithms MUST preserve the exact signatures in `waste_robot_sim/algorithms/uninformed.py` and `waste_robot_sim/algorithms/informed.py`:

```python
# waste_robot_sim/algorithms/uninformed.py
def bfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult: ...
def dfs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult: ...
def ucs(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult: ...

# waste_robot_sim/algorithms/informed.py
def manhattan_heuristic(a: Position, b: Position) -> float: ...
def greedy_best_first(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult: ...
def a_star(env: ResidentialEnvironment, start: Position, goal: Position) -> SearchResult: ...
```

### Behavioral Invariants (All 5 Algorithms)
- Input `env.get_neighbors(pos, include_dynamic=False)` is used for static grid pathfinding in this feature.
- If `start` or `goal` is out of bounds or impassable (`not env.is_passable(..., include_dynamic=False)`), return `SearchResult(algorithm=..., found=False, path=[], visited_order=[], path_cost=0.0, nodes_expanded=0, runtime_ms=...)`.
- If `start == goal` (and passable), return `SearchResult(algorithm=..., found=True, path=[start], visited_order=[start], path_cost=0.0, nodes_expanded=1, runtime_ms=...)`.
- When `found=True`:
  - `path[0] == start` and `path[-1] == goal`.
  - Every consecutive pair `(u, v)` in `path` has Manhattan distance `1`.
  - Every cell in `path` is passable (`grid[r][c] != CELL_WALL`).
  - `path_cost == sum(env.step_cost(cell) for cell in path[1:])`.
- Optimality invariants:
  - `len(bfs_result.path)` is minimal among all valid paths.
  - `ucs_result.path_cost == a_star_result.path_cost` (minimal total weighted cost).
  - `a_star_result.nodes_expanded <= ucs_result.nodes_expanded` (except rare equal-f tie-breaking on degenerate maps; strictly fewer on standard maps).

## 2. Residential Map JSON Contract (`maps/*.json`)

```json
{
  "name": "map_medium_20x20",
  "description": "Human-readable map description",
  "grid": [[0, 1, 2, 3, 4]],
  "robots": [{"id": "R1", "pos": [0, 1], "max_battery": 100, "max_capacity": 6}],
  "trash": [{"id": "T1", "pos": [1, 3], "amount": 2, "priority": 1}],
  "dynamic_obstacles": [{"id": "P1", "kind": "pedestrian", "pos": [5, 5]}]
}
```

Validation rules:
- `grid` must be a non-empty rectangular 2D array of integers in `{0, 1, 2, 3, 4}`.
- All robot and trash coordinates must be in bounds and not on `CELL_WALL`.

## 3. Interactive UI Contract (`ui/app.py` & `ui/renderer.py`)

### Controls (Buttons + Keyboard Shortcuts)
| Action | Keyboard | UI Button | Effect |
|---|---|---|---|
| Select Algorithm | `1`–`5` | BFS / DFS / UCS / Greedy / A* | Sets active algorithm and runs search |
| Start / Pause | `Space` | Start / Pause | Toggles automatic animation playback |
| Step Forward | `Right` | Step | Advances exploration or robot movement by 1 tick |
| Reset | `R` | Reset | Reloads current map to initial state |
| Switch Map | `M` | Next Map | Cycles to next JSON map in `maps/` |
| Adjust Speed | `+` / `-` | Speed - / + | Decreases or increases ticks per second (`2`..`30`) |
| Pick Target | Left-click cell | (Grid click) | Sets target to clicked passable cell and re-runs search |

### Required HUD Fields
- Active Map name & dimensions
- Active Algorithm name
- Robot ID, Position, Battery (`current / max`), Trash Load (`current / max`)
- Search Status (`Ready`, `Path Found`, `No Path Found`, or error)
- Metrics: `Path Cost`, `Steps`, `Nodes Expanded`, `Runtime (ms)`
- Color Legend for all cell types + Explored + Path
