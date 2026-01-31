Labyrinth Architect

About The Project
Labyrinth Architect is a Python-based tool designed to generate unique, perfect mazes and solve them automatically using algorithmic logic.

I created this project to demonstrate the practical application of Graph Theory, Stack Data Structures, and Search Algorithms (DFS) in a terminal environment. The program visualizes the process using Unicode block characters for a clean, legible output.

Note: This program is safe to run. It operates solely in memory (RAM) and does not read, write, or modify any files on your hard drive.

Features
Procedural Generation: Uses the Recursive Backtracker algorithm to ensure every maze is unique.

AI Solver: Automatically finds the path from the Start point to the End point.

Visual Output: Utilizes Unicode characters (Full Block) for clear visualization in the console.

Customizable Size: Users can define the dimensions of the maze.

No External Dependencies: Written entirely in pure Python (Standard Library).

Algorithms Used
1. Maze Generation: Recursive Backtracker
To generate the maze, I implemented the Recursive Backtracker algorithm.

It uses a Stack to keep track of the current path.

It visits a cell, marks it as visited, and randomly chooses a valid neighbor.

If it hits a dead end, it backtracks (pops from the stack) until it finds a cell with unvisited neighbors.

This ensures the maze is "perfect" (contains no loops, and every point is reachable).

2. Solving: Depth-First Search (DFS)
To find the solution, I used a standard Depth-First Search.

The algorithm explores as deep as possible along each branch before backtracking.

It maintains a visited set to avoid infinite loops.

Once the destination is found, the current stack represents the solution path.

Getting Started
Prerequisites
Python 3.x installed on your system.

A terminal that supports standard Unicode characters (e.g.PyCharm, VS Code Terminal, Windows Terminal, Linux/macOS Terminal).
