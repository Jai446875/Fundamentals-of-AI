# Fundamentals-of-AI
# 2D Grid Pathfinding: BFS vs. DFS Algorithm Documentation

**Authors:** Mosomos, Jairus John U. | Chavez, Floyd  
**Language:** Python 3.x  
**Dependencies:** Standard Library (`time`, `collections.deque`)  
**Domain:** Graph Theory & Search Algorithms  

---

## 📖 Overview

This repository contains a Python implementation of 2D grid pathfinding using **Breadth-First Search (BFS)** and **Depth-First Search (DFS)**. The program models a 2D grid-based maze where an agent navigates from a start coordinate `(0, 0)` to a target goal coordinate `(4, 4)` while avoiding static obstacles/walls represented by `1`s.

The code measures execution metrics including **nodes explored**, **visited cell counts**, **path length (steps)**, and **execution time (milliseconds)**, while providing visual ASCII grid output of the paths found.

---

## 🏗️ Code Structure & Architecture

The implementation consists of modular helper functions and core algorithms:

### 1. Spatial Validation Helper
* **`get_valid_neighbors(coord, grid, visited)`**
  * Evaluates cardinal 4-directional movement: **Up `(-1, 0)`**, **Down `(1, 0)`**, **Left `(0, -1)`**, **Right `(0, 1)`**.
  * Checks boundary limits (`0 <= row < rows` and `0 <= col < cols`).
  * Rejects obstacle cells (`grid[row][col] == 1`).
  * Prevents re-visiting already traversed coordinates.

### 2. Path Backtracking Helper
* **`reconstruct_path(parent_map, start, goal)`**
  * Backtracks through the `parent_map` (`child -> parent`) starting from `goal` until reaching `start`.
  * Reverses the sequence to return the ordered path from start to goal.

---

## 🔬 Core Algorithms Comparison

| Feature / Metric | Breadth-First Search (BFS) | Depth-First Search (DFS) |
| :--- | :--- | :--- |
| **Data Structure** | FIFO Queue (`collections.deque`) | LIFO Stack (Python `list`) |
| **Optimality Guarantee** | **Yes** (Guarantees shortest path) | **No** (Returns first valid path found) |
| **Time Complexity** | $O(V + E) = O(\text{Rows} \times \text{Cols})$ | $O(V + E) = O(\text{Rows} \times \text{Cols})$ |
| **Space Complexity** | $O(W)$ — proportional to max grid width | $O(D)$ — proportional to max search depth |
| **Exploration Style** | Concentric / Level-by-level wave | Deep branch probing |

---

## 📊 Sample Test Case & Output Visualization

### Input Grid Configuration
* `0` = Open Walkable Space
* `1` = Wall / Obstacle

```python
grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0]
]
start = (0, 0)
goal = (4, 4)
