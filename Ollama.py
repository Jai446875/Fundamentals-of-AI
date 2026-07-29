import time
from collections import deque


# ---------------------------------------------------------------------------
# 1. Boundary / obstacle checking helper
# ---------------------------------------------------------------------------
def get_valid_neighbors(coord, grid, visited):
    """
    Given a (row, col) coordinate, return the list of adjacent coordinates
    (up, down, left, right) that are:
      - inside the grid's index bounds
      - not an obstacle (value != 1)
      - not already visited
    """
    row, col = coord
    rows = len(grid)
    cols = len(grid[0])

    # 4-directional movement: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    valid_neighbors = []
    for d_row, d_col in directions:
        new_row, new_col = row + d_row, col + d_col

        # Boundary check
        if not (0 <= new_row < rows and 0 <= new_col < cols):
            continue

        # Obstacle check
        if grid[new_row][new_col] == 1:
            continue

        # Already visited check
        if (new_row, new_col) in visited:
            continue

        valid_neighbors.append((new_row, new_col))

    return valid_neighbors


# ---------------------------------------------------------------------------
# 2. Path reconstruction helper (shared by BFS and DFS)
# ---------------------------------------------------------------------------
def reconstruct_path(parent_map, start, goal):
    """Backtrack through parent_map from goal to start, then reverse it."""
    if goal not in parent_map and goal != start:
        return []  # goal was never reached

    path = [goal]
    current = goal
    while current != start:
        current = parent_map[current]
        path.append(current)

    path.reverse()
    return path


# ---------------------------------------------------------------------------
# 3. BFS - FIFO queue
# ---------------------------------------------------------------------------
def bfs(grid, start, goal):
    start_time = time.perf_counter()

    visited = [start]          # tracking list of visited coordinates
    parent_map = {}            # child -> parent
    queue = deque([start])     # FIFO structure
    nodes_explored = 0

    found = False
    while queue:
        current = queue.popleft()   # FIFO: pop from the front
        nodes_explored += 1

        if current == goal:
            found = True
            break

        for neighbor in get_valid_neighbors(current, grid, visited):
            visited.append(neighbor)
            parent_map[neighbor] = current
            queue.append(neighbor)  # enqueue at the back

    elapsed = time.perf_counter() - start_time
    path = reconstruct_path(parent_map, start, goal) if found else []

    return {
        "algorithm": "BFS",
        "found": found,
        "path": path,
        "path_length": len(path) if found else 0,
        "nodes_explored": nodes_explored,
        "visited_count": len(visited),
        "time_sec": elapsed,
    }


# ---------------------------------------------------------------------------
# 4. DFS - LIFO stack
# ---------------------------------------------------------------------------
def dfs(grid, start, goal):
    start_time = time.perf_counter()

    visited = [start]          # tracking list of visited coordinates
    parent_map = {}            # child -> parent
    stack = [start]            # LIFO structure (plain list)
    nodes_explored = 0

    found = False
    while stack:
        current = stack.pop()   # LIFO: pop from the top/end
        nodes_explored += 1

        if current == goal:
            found = True
            break

        for neighbor in get_valid_neighbors(current, grid, visited):
            visited.append(neighbor)
            parent_map[neighbor] = current
            stack.append(neighbor)  # push onto the top

    elapsed = time.perf_counter() - start_time
    path = reconstruct_path(parent_map, start, goal) if found else []

    return {
        "algorithm": "DFS",
        "found": found,
        "path": path,
        "path_length": len(path) if found else 0,
        "nodes_explored": nodes_explored,
        "visited_count": len(visited),
        "time_sec": elapsed,
    }


# ---------------------------------------------------------------------------
# 5. Display helpers
# ---------------------------------------------------------------------------
def print_grid_with_path(grid, path, start, goal):
    """Print the grid with the path marked, for visual inspection."""
    path_set = set(path)
    rows, cols = len(grid), len(grid[0])

    for r in range(rows):
        row_str = ""
        for c in range(cols):
            coord = (r, c)
            if coord == start:
                row_str += " S "
            elif coord == goal:
                row_str += " G "
            elif grid[r][c] == 1:
                row_str += " # "
            elif coord in path_set:
                row_str += " * "
            else:
                row_str += " . "
        print(row_str)
    print()


def print_metrics(result):
    print(f"--- {result['algorithm']} ---")
    print(f"  Path found      : {result['found']}")
    print(f"  Path length     : {result['path_length']} steps")
    print(f"  Nodes explored  : {result['nodes_explored']}")
    print(f"  Nodes visited   : {result['visited_count']}")
    print(f"  Time taken      : {result['time_sec']*1000:.4f} ms")
    if result["found"]:
        print(f"  Path            : {result['path']}")
    print()


# ---------------------------------------------------------------------------
# 6. Test harness
# ---------------------------------------------------------------------------
def run_test(name, grid, start, goal):
    print("=" * 60)
    print(f"TEST CASE: {name}")
    print("=" * 60)
    print("Grid (0 = open, 1 = obstacle):")
    for row in grid:
        print(row)
    print()

    bfs_result = bfs(grid, start, goal)
    dfs_result = dfs(grid, start, goal)

    print_metrics(bfs_result)
    if bfs_result["found"]:
        print("BFS path visualization:")
        print_grid_with_path(grid, bfs_result["path"], start, goal)

    print_metrics(dfs_result)
    if dfs_result["found"]:
        print("DFS path visualization:")
        print_grid_with_path(grid, dfs_result["path"], start, goal)

    print(f"NOTE: BFS guarantees the shortest path on an unweighted grid; "
          f"DFS does not. BFS steps={bfs_result['path_length']}, "
          f"DFS steps={dfs_result['path_length']}\n")


if __name__ == "__main__":
    # --- Test 1: simple open grid ---
    grid1 = [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
    ]
    run_test("Simple maze", grid1, start=(0, 0), goal=(4, 4))