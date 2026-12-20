# Feature Specification: Residential Pathfinding & Interactive Map Visualizer

**Feature Branch**: `001-pathfinding-and-visualizer`

**Created**: 2026-12-20

**Status**: Draft

**Input**: User description: "Uninformed & Informed Search (BFS, DFS, UCS, Greedy Best-First, A*) and Basic Interactive 2D Map Visualizer for the Autonomous Waste Collection Robot in Residential Areas (Project T6)"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - View Residential Map and Control Simulation (Priority: P1)

An operator or evaluator opens the waste collection simulation and immediately sees a clear 2D layout of a residential neighborhood, including normal roads, impassable buildings/walls, restricted hazard zones, trash collection points, waste dump stations, charging stations, and robots. The operator can start, pause, advance step-by-step, reset the simulation, and adjust playback speed.

**Why this priority**: Visual feedback is essential to inspect map layouts, verify robot movement, and demonstrate the system during live evaluation.

**Independent Test**: Can be fully tested by loading a residential map and verifying that all map elements render distinctly and that Start, Pause, Step, Reset, and speed controls respond accurately without running any optimization or multi-robot allocation yet.

**Acceptance Scenarios**:

1. **Given** a valid residential map is loaded, **When** the simulation window opens, **Then** every cell type (road, building/wall, restricted zone, dump station, charging station), robot, and trash point is visually distinguishable with a clear legend or status display.
2. **Given** a robot has a planned route on the map, **When** the operator presses Start or Step, **Then** the robot advances along the planned path cell by cell without passing through walls or leaving map boundaries.
3. **Given** a simulation is running, **When** the operator presses Pause or Reset, **Then** movement immediately halts (Pause) or returns the robot and exploration overlays to their initial state (Reset).

---

### User Story 2 - Uninformed Search Pathfinding (BFS, DFS, UCS) (Priority: P1)

An operator selects an uninformed search method (Breadth-First Search, Depth-First Search, or Uniform-Cost Search) to navigate a robot from its current location to a chosen target (trash point, dump station, or charging station) without using distance heuristics. The system computes the path, highlights the explored cells in order, draws the resulting path, and reports performance metrics.

**Why this priority**: Uninformed search is the first required algorithm group in Topic T6 and establishes the baseline for comparing heuristic-guided search.

**Independent Test**: Can be fully tested by executing BFS, DFS, and UCS on standard maps with known start and target positions and verifying path validity, cost optimality (shortest hop count for BFS, lowest weighted cost for UCS), and recorded metrics.

**Acceptance Scenarios**:

1. **Given** a reachable target on a residential map with uniform road costs, **When** the operator runs BFS, **Then** the system returns a valid path with the minimum number of steps and records the exact exploration order and count of expanded cells.
2. **Given** a reachable target where the shortest-hop route crosses a high-cost restricted zone while a slightly longer safe detour exists, **When** the operator runs UCS, **Then** the system chooses the lower total-cost safe route rather than the high-cost restricted route.
3. **Given** a reachable target on a residential map, **When** the operator runs DFS, **Then** the system returns a valid collision-free path from start to target without entering infinite loops.

---

### User Story 3 - Informed Search Pathfinding (Greedy Best-First & A*) (Priority: P1)

An operator selects an informed search method (Greedy Best-First Search or A*) to guide the robot toward a target using an estimated distance-to-goal heuristic combined with movement cost awareness. The operator observes the explored area, the final route, and quantitative metrics showing the efficiency gain over uninformed search.

**Why this priority**: Informed search (especially A*) is the core pathfinding requirement of Topic T6 and will later serve as the shared routing engine for route optimization, multi-robot assignment, and dynamic re-planning.

**Independent Test**: Can be fully tested by executing Greedy Best-First Search and A* on the same maps as User Story 2 and verifying that A* matches UCS's optimal total cost while expanding fewer or equal cells.

**Acceptance Scenarios**:

1. **Given** a reachable target on a map containing walls and restricted hazard zones, **When** the operator runs A*, **Then** the system returns a minimum-cost path equal in total cost to UCS while exploring fewer cells than UCS on open or partially obstructed maps.
2. **Given** a reachable target on a residential map, **When** the operator runs Greedy Best-First Search, **Then** the system prioritizes cells closest to the target and returns a valid path (which may have higher total cost than A* around obstacles or restricted zones).
3. **Given** a completed informed search run, **When** the operator inspects the status panel, **Then** the panel displays algorithm name, path found status, total path cost, number of steps, number of expanded cells, and elapsed computation time.

---

### User Story 4 - Interactive Algorithm Switching & Multi-Map Comparison (Priority: P2)

An operator switches between all five search algorithms (BFS, DFS, UCS, Greedy Best-First, A*) and across multiple residential maps (e.g., small and medium neighborhoods) from the interface without restarting the application, allowing direct side-by-side comparison of exploration behavior and metrics.

**Why this priority**: Direct interactive switching makes classroom demonstration and oral Q&A verification fast and convincing.

**Independent Test**: Can be tested by cycling through all five algorithms on at least two different maps within a single session and verifying that overlays and metrics refresh cleanly each time.

**Acceptance Scenarios**:

1. **Given** one algorithm has finished running on a map, **When** the operator selects a different algorithm and triggers Run, **Then** previous exploration highlights and paths clear cleanly and the new algorithm's results appear accurately.
2. **Given** multiple residential maps are available, **When** the operator selects another map, **Then** the grid, robots, trash points, stations, and metrics reset to match the newly loaded map.

---

### Edge Cases

- **Unreachable target**: When the target is completely walled off from the robot, all five algorithms MUST terminate cleanly without hanging, report that no path was found, and display a clear "No path found" status.
- **Start equals target**: When the robot is already at the target position, every algorithm MUST immediately report a found path of zero cost containing only the starting position.
- **Restricted zone trade-off**: When a restricted zone offers a shorter hop path than a normal road detour, BFS minimizes hop count while UCS and A* minimize total weighted cost.
- **Map boundaries**: Robots and search expansions MUST never step outside the rectangular grid boundaries.
- **Invalid or missing map**: Attempting to load a missing or malformed map MUST show a clear error message rather than crashing unexpectedly.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST load residential neighborhood maps containing grid dimensions, roads, impassable walls, restricted hazard zones, dump stations, charging stations, robots, and trash points.
- **FR-002**: System MUST render the loaded residential map in an interactive 2D window with visually distinct colors or markers for every entity type, explored cells, and the computed path.
- **FR-003**: System MUST provide interactive simulation controls allowing the user to select an algorithm (BFS, DFS, UCS, Greedy Best-First, A*), start, pause, step forward, reset, and adjust playback speed.
- **FR-004**: System MUST implement three Uninformed Search algorithms (BFS, DFS, UCS) operating on four-directional movement (up, down, left, right) without traversing impassable walls.
- **FR-005**: System MUST implement two Informed Search algorithms (Greedy Best-First Search and A*) using an admissible distance heuristic (Manhattan distance scaled by minimum step cost) for A* to guarantee cost optimality.
- **FR-006**: System MUST account for terrain movement costs during cost-aware searches (UCS and A*), assigning normal road cells a base cost of 1 and restricted hazard zones a higher penalty cost of 5.
- **FR-007**: Every search execution MUST return and display standardized metrics: algorithm name, success flag, ordered path, ordered list of explored cells, total path cost, count of expanded cells, and computation time in milliseconds.
- **FR-008**: System MUST gracefully handle unreachable targets and start-equals-goal cases across all five algorithms without infinite loops or crashes.
- **FR-009**: System MUST display a real-time status panel showing the active robot's position, battery level, trash load versus capacity, active algorithm, and latest search metrics.
- **FR-010**: System MUST allow switching between at least two distinct residential maps (small and medium) within the simulation session.

### Key Entities *(include if feature involves data)*

- **Residential Map**: A 2D grid representing a neighborhood with roads, walls, restricted hazard zones, dump stations, and charging stations.
- **Robot**: An autonomous collector positioned on the map with current coordinates, battery level, maximum battery, current trash load, and maximum trash capacity.
- **Trash Point**: A target location on the map holding a quantity of waste and an optional priority level, tracked as collected or uncollected.
- **Search Outcome**: The standardized output of any pathfinding run, containing success status, route coordinates, exploration trace, total weighted cost, expanded cell count, and runtime.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All five algorithms (BFS, DFS, UCS, Greedy Best-First, A*) return valid, wall-free routes on 100% of reachable test cases and terminate cleanly on 100% of unreachable test cases.
- **SC-002**: On every reachable test case, A* produces the exact same minimum total path cost as UCS (100% optimality match) while expanding strictly fewer or equal cells than UCS.
- **SC-003**: On residential maps up to 20x20 cells, every single-target pathfinding query completes in under 100 milliseconds.
- **SC-004**: An evaluator can load the simulation, run and visually compare all five algorithms on a map, and read all performance metrics in under 2 minutes without consulting source code.

## Assumptions

- **Movement model**: Robots move in 4 cardinal directions (up, down, left, right); diagonal movement is excluded in this phase to keep Manhattan distance strictly admissible.
- **Static obstacle scope**: This feature focuses on static walls and weighted restricted zones; moving pedestrians/vehicles, dynamic re-planning, multi-robot task allocation (CSP), visit-order optimization (Local Search), and adversarial interaction are deferred to subsequent feature specifications.
- **Single-target focus**: Each search invocation computes a path from one starting position to one selected target (such as the nearest uncollected trash point or a selected target cell).
- **Default terrain costs**: Normal road cost is 1.0 and restricted hazard zone cost is 5.0 unless overridden by map configuration.
