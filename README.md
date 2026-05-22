# Eight Puzzle Solver — AI Search Algorithms

Python implementation of state-space search algorithms to solve the classic Eight Puzzle problem. Built as the final project for BU CS111 (Introduction to Computer Science).

## Algorithms Implemented

- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Greedy Best-First Search
- A* Search

## Files

| File | Description |
|------|-------------|
| `eight_puzzle.py` | Driver — creates searchers, runs puzzles, compares algorithms |
| `searcher.py` | Search algorithm implementations (BFS, DFS, Greedy, A*) |
| `state.py` | State representation and heuristic functions |
| `board.py` | Board class — tile manipulation, move generation |
| `timer.py` | Performance timing utility |

## Running

```bash
python eight_puzzle.py
```

## Concepts

- State-space search and graph traversal
- Heuristic functions (Manhattan distance, misplaced tiles)
- Algorithm comparison (time, memory, optimality)
