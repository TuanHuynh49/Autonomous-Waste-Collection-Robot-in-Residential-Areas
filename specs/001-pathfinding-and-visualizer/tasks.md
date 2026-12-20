---

description: "Actionable, dependency-ordered task list for Residential Pathfinding & Interactive Map Visualizer"
---

# Tasks: Residential Pathfinding & Interactive Map Visualizer

**Input**: Design documents from `/specs/001-pathfinding-and-visualizer/`

**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/pathfinding-and-ui-contracts.md`, `quickstart.md`

**Tests**: Included per Constitution Principle IV (every algorithm group MUST have deterministic `pytest` unit tests covering standard maps and edge cases).

**Organization**: Tasks are grouped by user story so each increment can be implemented, tested, and explained independently.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: User story label (`US1`, `US2`, `US3`, `US4`) for story phases only
- Exact repository-relative file paths included in every task

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure local Python 3.9 virtual environment and dependencies are ready for headless tests and Pygame rendering.

- [X] T001 Create `.venv` and install pinned dependencies (`pygame`, `matplotlib`, `numpy`, `pytest`) from `requirements.txt`
- [X] T002 Verify existing baseline map loader test passes via `pytest waste_robot_sim/tests/test_environment.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Harden shared map loading and provide the second residential map (`20x20`) required across all search and UI stories.

**⚠️ CRITICAL**: Complete before starting user story implementation.

- [X] T003 Add rectangular grid, valid cell code (`{0, 1, 2, 3, 4}`), and in-bounds entity validation to `ResidentialEnvironment.from_json` in `waste_robot_sim/core/environment.py` (enforcing `ResidentialEnvironment.grid`, `ResidentialEnvironment.rows`, `ResidentialEnvironment.cols` constraints in `data-model.md`) and add malformed-map tests in `waste_robot_sim/tests/test_environment.py`
- [X] T004 [P] Create the 20x20 residential neighborhood test map with walls, restricted hazard zones, dump stations, charging stations, robots, and trash points in `waste_robot_sim/maps/map_medium_20x20.json` per the JSON schema in `contracts/pathfinding-and-ui-contracts.md`

**Checkpoint**: Foundation ready — `core/environment.py` validates maps cleanly and both `10x10` and `20x20` maps are available.

---

## Phase 3: User Story 1 - View Residential Map and Control Simulation (Priority: P1) 🎯 MVP

**Goal**: Render any residential JSON map in an interactive 2D Pygame window with distinct cell/entity visuals, status HUD, and Start/Pause/Step/Reset/Speed playback controls.

**Independent Test**: Run `python main.py`, confirm all cell types, robots, trash points, and stations render distinctly, and verify Start (`Space`), Pause (`Space`), Step (`Right`), Reset (`R`), Speed (`+`/`-`), and click-to-pick-target respond cleanly.

### Implementation for User Story 1

- [ ] T005 [P] [US1] Add HUD text, button, hover, active-button, and target-highlight color constants in `waste_robot_sim/ui/colors.py`
- [ ] T006 [US1] Implement `SimulationRenderer` in `waste_robot_sim/ui/renderer.py` to draw the scaled 2D grid, cell types, explored cells overlay, planned path line, trash points, robots, target marker, color legend, and right-hand sidebar HUD (reading `Robot` fields from `data-model.md`)
- [ ] T007 [US1] Implement `SimulationSession` and the Pygame main loop in `waste_robot_sim/ui/app.py` with Start/Pause (`Space`), Step (`Right`), Reset (`R`), Speed (`+`/`-`, enforcing `SimulationSession.steps_per_second` in `data-model.md`), and left-click passable target selection (enforcing `SimulationSession.selected_target`, `SimulationSession.explored_step`, `SimulationSession.path_step` state transitions in `data-model.md`)
- [ ] T008 [US1] Verify `waste_robot_sim/main.py` launches `ui.app.run_app()` cleanly and displays the `10x10` map with responsive playback controls

**Checkpoint**: User Story 1 works independently as a visual MVP before any search algorithm is wired in.

---

## Phase 4: User Story 2 - Uninformed Search Pathfinding: BFS, DFS, UCS (Priority: P1)

**Goal**: Implement BFS, DFS, and UCS from scratch returning standardized `SearchResult` metrics and wire them into the visualizer.

**Independent Test**: Run `pytest tests/test_uninformed.py` to verify BFS shortest-hop optimality, UCS minimum weighted-cost optimality around restricted zones, DFS cycle-free pathfinding, and edge cases (`start == goal`, unreachable goal).

### Tests for User Story 2

- [ ] T009 [P] [US2] Write unit tests for `bfs`, `dfs`, and `ucs` (valid paths, BFS minimal hop count, UCS restricted-zone avoidance, `start == goal`, unreachable target, out-of-bounds/wall inputs) in `waste_robot_sim/tests/test_uninformed.py`

### Implementation for User Story 2

- [X] T010 [US2] Implement `bfs` using `collections.deque` with path reconstruction, `visited_order`, cost calculation, and docstring (data structures + complexity) in `waste_robot_sim/algorithms/uninformed.py` (enforcing `SearchResult.algorithm`, `SearchResult.path`, `SearchResult.visited_order`, `SearchResult.path_cost`, `SearchResult.nodes_expanded`, `SearchResult.runtime_ms` in `data-model.md`)
- [ ] T011 [US2] Implement iterative `dfs` using an explicit stack with cycle-safe `visited` set and docstring in `waste_robot_sim/algorithms/uninformed.py` (enforcing `SearchResult` fields in `data-model.md`)
- [ ] T012 [US2] Implement `ucs` using `heapq` keyed by `(g_cost, counter, pos)` with `env.step_cost` terrain weights and docstring in `waste_robot_sim/algorithms/uninformed.py` (enforcing `SearchResult.path_cost` weighted-cost invariant in `data-model.md`)
- [ ] T013 [US2] Connect BFS (`1`), DFS (`2`), and UCS (`3`) selectors and live search metric display (`Path Cost`, `Steps`, `Nodes Expanded`, `Runtime`) in `waste_robot_sim/ui/app.py` and `waste_robot_sim/ui/renderer.py`

**Checkpoint**: `pytest tests/test_uninformed.py` passes 100%, and BFS/DFS/UCS can be visually compared in `python main.py`.

---

## Phase 5: User Story 3 - Informed Search Pathfinding: Greedy Best-First & A* (Priority: P1)

**Goal**: Implement Greedy Best-First Search and A\* with admissible Manhattan heuristic so A\* matches UCS minimum cost while expanding fewer cells.

**Independent Test**: Run `pytest tests/test_informed.py` to verify `a_star` matches `ucs` `path_cost` on all reachable maps, expands `<= ucs.nodes_expanded` on standard maps, and both `greedy_best_first` and `a_star` handle all edge cases cleanly.

### Tests for User Story 3

- [ ] T014 [P] [US3] Write unit tests for `manhattan_heuristic`, `greedy_best_first`, and `a_star` (admissibility, `a_star.path_cost == ucs.path_cost`, `a_star.nodes_expanded <= ucs.nodes_expanded`, `< 100 ms` runtime on `20x20`, `start == goal`, unreachable target) in `waste_robot_sim/tests/test_informed.py`

### Implementation for User Story 3

- [X] T015 [US3] Implement `greedy_best_first` using `heapq` keyed by `(h_cost, counter, pos)` with `manhattan_heuristic` and docstring in `waste_robot_sim/algorithms/informed.py` (enforcing `SearchResult` fields in `data-model.md`)
- [ ] T016 [US3] Implement `a_star` using `heapq` keyed by `(f_cost, h_cost, counter, pos)` with `f = g + h` (`h = manhattan_heuristic * DEFAULT_STEP_COST`) and docstring documenting admissibility/consistency in `waste_robot_sim/algorithms/informed.py` (enforcing `SearchResult.path_cost` and `SearchResult.nodes_expanded` in `data-model.md`)
- [ ] T017 [US3] Connect Greedy (`4`) and A\* (`5`) selectors into the algorithm dispatcher and sidebar controls in `waste_robot_sim/ui/app.py`

**Checkpoint**: `pytest tests/test_informed.py` passes 100%, and all 5 algorithms run visually in `python main.py`.

---

## Phase 6: User Story 4 - Interactive Algorithm Switching & Multi-Map Comparison (Priority: P2)

**Goal**: Allow seamless switching across all 5 algorithms and across multiple residential maps (`10x10`, `20x20`) in one session with clean state resets and error feedback.

**Independent Test**: Launch `python main.py`, cycle through all 5 algorithms on `map_small_10x10.json`, press `M` (or click `Next Map`) to switch to `map_medium_20x20.json`, and verify clean overlay/metric reset without restarting.

### Implementation for User Story 4

- [ ] T018 [US4] Implement automatic JSON map discovery in `waste_robot_sim/maps/` and `Next Map` (`M` key + sidebar button) switching in `waste_robot_sim/ui/app.py` (enforcing `SimulationSession.map_paths` and `SimulationSession.current_map_index` in `data-model.md`)
- [ ] T019 [US4] Ensure algorithm switching (`1`–`5` or sidebar buttons) clears prior `visited_order`/`path` overlays, resets animation indices, and updates robot/search status messages cleanly in `waste_robot_sim/ui/app.py`
- [ ] T020 [US4] Add graceful error banner handling in `waste_robot_sim/ui/app.py` and `waste_robot_sim/ui/renderer.py` so a missing or malformed map displays an error message without crashing the simulator

**Checkpoint**: All 4 user stories work seamlessly together in a single interactive session.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final verification of Constitution compliance, docstrings for oral Q&A, performance target (`< 100 ms`), and end-to-end quickstart validation.

- [ ] T021 [P] Review docstrings, Python 3.8+/3.9 type hints (`Optional`/`Union`), and code clarity across `waste_robot_sim/algorithms/uninformed.py`, `waste_robot_sim/algorithms/informed.py`, `waste_robot_sim/ui/renderer.py`, and `waste_robot_sim/ui/app.py`
- [ ] T022 Run full `pytest -v` test suite and verify SC-001, SC-002, and SC-003 (`< 100 ms` on `20x20`) pass
- [ ] T023 Execute the manual walkthrough checklist in `specs/001-pathfinding-and-visualizer/quickstart.md` using `python waste_robot_sim/main.py`

---

## Dependencies & Execution Order

### Phase Dependencies
- **Phase 1 (Setup)** → **Phase 2 (Foundational)** → **Phases 3, 4, 5 (P1 User Stories)** → **Phase 6 (US4 P2)** → **Phase 7 (Polish)**
- **Parallelizable across 2 team members after Phase 2**:
  - **Member A** executes **Phase 4 (US2: Uninformed)** and **Phase 5 (US3: Informed)** in `algorithms/` and `tests/`.
  - **Member B** executes **Phase 3 (US1: Pygame Visualizer)** in `ui/` and `main.py`.
  - Both converge cleanly at `T013`, `T017`, and **Phase 6 (US4)** integration.

### Parallel Example: After Phase 2 Completes
```text
Member A: T009 -> T010 -> T011 -> T012 -> T014 -> T015 -> T016
Member B: T005 -> T006 -> T007 -> T008
Integration: T013 -> T017 -> T018 -> T019 -> T020 -> T021..T023
```

### Implementation Strategy (Recommended for Learning & Oral Defense)
1. **Phase 1 + 2**: Setup `.venv` + map validation + `20x20` map.
2. **Phase 4 + 5 (Algorithms first) OR Phase 3 (GUI first)**: Execute one phase at a time with `speckit-implement`, run `pytest` after each phase, and walk through the algorithm logic before advancing to the next phase.
3. **Phase 6 + 7**: Full interactive comparison + quickstart verification.
