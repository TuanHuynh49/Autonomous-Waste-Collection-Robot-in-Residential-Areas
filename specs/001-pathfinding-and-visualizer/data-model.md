# Data Model: Residential Pathfinding & Interactive Map Visualizer

**Feature**: `001-pathfinding-and-visualizer`  
**Date**: 2026-12-20

## 1. Existing Core Entities (Reused Without Breaking Changes)

### `ResidentialEnvironment` (`core/environment.py`)
- `grid: List[List[int]]` — 2D grid using cell codes from `core/config.py`:
  - `0` (`CELL_EMPTY`): road, step cost `1.0`
  - `1` (`CELL_WALL`): impassable building/wall
  - `2` (`CELL_RESTRICTED`): hazard/restricted zone, step cost `5.0`
  - `3` (`CELL_DUMP`): waste dump station, step cost `1.0`
  - `4` (`CELL_CHARGE`): battery charging station, step cost `1.0`
- `rows: int`, `cols: int` — grid dimensions (`rows > 0`, `cols > 0`).
- `robots: Dict[str, Robot]` — indexed by `robot_id`.
- `trash_nodes: Dict[str, TrashNode]` — indexed by `trash_id`.
- `dynamic_obstacles: List[DynamicObstacle]` — stored in map JSON; ignored when `include_dynamic=False` for static pathfinding phase.

### `Robot` (`core/models.py`)
- `robot_id: str`
- `position: Tuple[int, int]`
- `max_battery: float`, `battery: float`
- `max_capacity: float`, `current_load: float`
- `sensor_radius: int`

### `TrashNode` (`core/models.py`)
- `trash_id: str`
- `position: Tuple[int, int]`
- `amount: float`
- `priority: int`
- `collected: bool`

### `SearchResult` (`core/interfaces.py`)
- `algorithm: str` — `"BFS" | "DFS" | "UCS" | "Greedy" | "A*"`
- `found: bool` — `True` if target reached, `False` otherwise
- `path: List[Position]` — ordered `[start, ..., goal]` (empty if `found=False`; `[start]` if `start == goal`)
- `visited_order: List[Position]` — ordered list of expanded cells for visual playback
- `path_cost: float` — sum of `env.step_cost(pos)` for every move entered along `path[1:]` (`0.0` if `start == goal` or `not found`)
- `nodes_expanded: int` — count of cells expanded (`len(visited_order)`)
- `runtime_ms: float` — pure search computation time in milliseconds (`time.perf_counter()`)

## 2. UI Playback State (New, Contained in `ui/app.py`)

### `SimulationSession`
- `map_paths: List[Path]` — available JSON maps discovered in `maps/` (e.g., `map_small_10x10.json`, `map_medium_20x20.json`)
- `current_map_index: int`
- `env: ResidentialEnvironment`
- `active_robot_id: str` — default first robot in map (e.g., `"R1"`)
- `selected_target: Optional[Position]` — defaults to first uncollected trash position; updated when user clicks a passable cell
- `selected_algorithm: str` — `"BFS" | "DFS" | "UCS" | "Greedy" | "A*"`
- `last_result: Optional[SearchResult]`
- `explored_step: int` — animation index into `last_result.visited_order`
- `path_step: int` — animation index into `last_result.path`
- `is_playing: bool`
- `steps_per_second: int` — adjustable playback speed (e.g., `2` to `30`, default `10`)
- `status_message: str` — user-facing status (e.g., `"Ready"`, `"Path found"`, `"No path found"`, error banner)

## 3. State Transitions

1. **Map Load / Switch**: Load JSON → reset `env`, `active_robot_id`, `selected_target`, clear `last_result`, set `explored_step = 0`, `path_step = 0`, `is_playing = False`.
2. **Algorithm Run**: Call selected search function `(env, robot.position, selected_target)` → store `last_result`, reset `explored_step = 0`, `path_step = 0`.
3. **Playback Tick (Play or Step)**:
   - Phase A (Exploration): Increment `explored_step` until `explored_step == len(visited_order)`.
   - Phase B (Movement): If `found=True`, advance `path_step` and update `robot.position = path[path_step]` (decrementing battery by `DEFAULT_BATTERY_COST_PER_STEP` per step, capped at `0.0`) until reaching `goal`.
4. **Reset**: Reload current map JSON cleanly so robot position, battery, trash state, and overlays return to initial state.
