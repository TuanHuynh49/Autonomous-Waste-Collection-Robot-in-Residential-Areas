# Research & Technical Decisions: Residential Pathfinding & Interactive Map Visualizer

**Feature**: `001-pathfinding-and-visualizer`  
**Date**: 2026-12-20

## Decision 1: Search Data Structures & Deterministic Tie-Breaking

- **Decision**:
  - **BFS**: `collections.deque` (FIFO queue) with a `visited` set marked upon enqueue to avoid duplicate frontier entries and guarantee shortest hop count.
  - **DFS**: Iterative explicit `list` stack with a `visited` set (avoiding Python recursion depth limits on 20x20+ grids) and reversed neighbor push order so exploration follows `DIRECTIONS_4` naturally.
  - **UCS**: `heapq` min-priority queue keyed by `(g_cost, counter, pos)` with `best_cost` dictionary tracking the lowest known path cost to each cell.
  - **Greedy Best-First Search**: `heapq` min-priority queue keyed by `(h_cost, counter, pos)` with a `visited` set.
  - **A\***: `heapq` min-priority queue keyed by `(f_cost, h_cost, counter, pos)` where `f_cost = g_cost + h_cost`, using `best_cost` dictionary to allow relaxing better paths.
- **Rationale**: Standard textbook implementations (Russell & Norvig, Chapter 3) that are easy to read, trace by hand, and explain during oral Q&A. Using a monotonic `counter` prevents tuple comparison errors and ensures deterministic tie-breaking.
- **Alternatives considered**:
  - Recursive DFS: rejected due to stack overflow risk on larger maps and harder `visited_order` tracing.
  - External graph libraries (`networkx`): rejected because course evaluation requires implementing AI search algorithms directly from scratch.

## Decision 2: Admissible Heuristic Function for Informed Search

- **Decision**: Use Manhattan distance multiplied by `DEFAULT_STEP_COST` (`1.0`):
  $$h(n) = (|r_n - r_{\text{goal}}| + |c_n - c_{\text{goal}}|) \times 1.0$$
- **Rationale**: On a 4-directional grid where every step costs at least `DEFAULT_STEP_COST = 1.0` (and restricted hazard zones cost `5.0`), Manhattan distance never overestimates the true remaining cost (`h(n) <= h*(n)`), making it both **admissible** and **consistent**. Therefore A\* is mathematically guaranteed to return the exact minimum-cost path matching UCS.
- **Alternatives considered**:
  - Euclidean distance: admissible, but looser than Manhattan on a 4-directional grid, causing A\* to expand more nodes.
  - Weighted A\* (`f = g + w * h`, `w > 1`): faster on huge maps, but loses optimality guarantee (violates SC-002).

## Decision 3: Pygame 2D Visualizer Architecture & Controls

- **Decision**: Split the Pygame window into two regions:
  - **Left Canvas**: Grid rendering (`SimulationRenderer`) scaling cell size dynamically to fit `10x10` or `20x20` maps cleanly, drawing cell types, exploration wave (`visited_order`), planned path, trash points, stations, and the robot.
  - **Right Sidebar (~320px)**: Clickable buttons + keyboard shortcuts for Algorithm (`1`–`5`: BFS, DFS, UCS, Greedy, A\*), Map (`M` to cycle maps), Playback (`Space`: Start/Pause, `Right`: Step, `R`: Reset, `+`/`-`: Speed), Target selector (click any passable cell or auto-select nearest uncollected trash), plus live Robot & Search metrics HUD.
- **Rationale**: Combining clickable buttons with keyboard shortcuts makes live classroom demos fast and resilient, while keeping rendering logic in `ui/renderer.py` separate from event loop/state management in `ui/app.py`.
- **Alternatives considered**:
  - Tkinter Canvas: built-in, but less smooth for frame-based animation and exploration wave playback.
  - Web UI (Flask/HTML Canvas): violates Constitution technical stack discipline (unnecessary web backend).

## Decision 4: Headless Testability & Python 3.9 Compatibility

- **Decision**: Keep `algorithms/` and `core/` 100% independent of `pygame` so all unit tests run headless via `pytest`. Use `typing.Optional`, `typing.List`, `typing.Dict`, `typing.Tuple` throughout for Python 3.8+/3.9 compatibility (verified workspace runtime is Python 3.9.13).
- **Rationale**: Satisfies Constitution Principles IV and V; allows automated testing without display/GPU dependencies.
- **Alternatives considered**:
  - Coupling rendering callbacks directly inside search loops: rejected because it breaks separation of concerns and slows down benchmarking (`runtime_ms` would include drawing time).
