# Graf Teorisi — Depth-First Search (DFS)

Python implementation of Depth-First Search (DFS) on an adjacency matrix graph, computing **visit** and **finish** timestamps for each vertex.

## Features

- Reads a comma-separated adjacency matrix from `G.txt` using NumPy
- Runs recursive DFS and tracks discovery (`Visit`) and completion (`Finish`) times
- Prints a formatted table of node labels (`A`, `B`, `C`, ...) with their timestamps

## Getting Started

```bash
# Clone the repository
git clone https://github.com/metehanbucan/graf_teorisi.git
cd graf_teorisi

# Install NumPy if not installed
pip install numpy

# Run the DFS script
python graph.py
```

## Project Structure

```text
graf_teorisi/
├── graph.py   # Adjacency matrix reader and DFS traversal
├── main.py    # Entry script
└── G.txt      # Input adjacency matrix
```
