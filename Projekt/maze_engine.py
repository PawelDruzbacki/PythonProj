import random

class Maze:
    def __init__(self, width, height):
        self.width = width if width % 2 != 0 else width + 1
        self.height = height if height % 2 != 0 else height + 1

        self.WALL = '██'
        self.PATH = '  '
        self.SOLUTION = '··'
        self.START_MARK = 'S '
        self.END_MARK = 'E '
        self.grid = [[self.WALL for _ in range(self.width)] for _ in range(self.height)]
        self.start = (1, 1)
        self.end = (self.width - 2, self.height - 2)

    def generate(self):
        """Generates the maze using the Recursive Backtracker algorithm."""
        stack = [self.start]
        self.grid[self.start[1]][self.start[0]] = self.PATH

        while stack:
            current_x, current_y = stack[-1]
            neighbors = self._get_neighbors(current_x, current_y, check_wall=True)

            if neighbors:
                next_x, next_y = random.choice(neighbors)
                wall_x = (current_x + next_x) // 2
                wall_y = (current_y + next_y) // 2
                self.grid[wall_y][wall_x] = self.PATH
                self.grid[next_y][next_x] = self.PATH
                stack.append((next_x, next_y))
            else:
                stack.pop()

        self.grid[self.start[1]][self.start[0]] = self.START_MARK
        self.grid[self.end[1]][self.end[0]] = self.END_MARK

    def solve(self):
        """Solves the maze by finding a path from Start to End using DFS."""
        stack = [self.start]
        visited = set()
        path_set = set()

        while stack:
            x, y = stack[-1]

            if (x, y) == self.end:
                for px, py in stack:
                    path_set.add((px, py))
                break

            visited.add((x, y))

            neighbors = self._get_neighbors(x, y, check_wall=False)
            unvisited = [n for n in neighbors if n not in visited]

            if unvisited:
                stack.append(unvisited[0])
            else:
                stack.pop()

        for y in range(self.height):
            for x in range(self.width):
                if (x, y) in path_set:
                    if (x, y) != self.start and (x, y) != self.end:
                        self.grid[y][x] = self.SOLUTION

        return len(path_set) > 0

    def _get_neighbors(self, x, y, check_wall=True):
        """Returns a list of valid neighbors."""
        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)] if check_wall else [(0, -1), (0, 1), (-1, 0), (1, 0)]
        candidates = []

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if 0 < nx < self.width - 1 and 0 < ny < self.height - 1:
                if check_wall:
                    if self.grid[ny][nx] == self.WALL:
                        candidates.append((nx, ny))
                else:
                    if self.grid[ny][nx] != self.WALL:
                        candidates.append((nx, ny))
        return candidates

    def get_grid_string(self):
        """Converts the grid 2D array into a single string for display."""
        return "\n".join(["".join(row) for row in self.grid])