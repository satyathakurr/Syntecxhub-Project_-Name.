from flask import Flask, request, jsonify
from flask_cors import CORS
import heapq

app = Flask(__name__)
CORS(app)


# Heuristic Function (Manhattan Distance)
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# Get Valid Neighbors
def get_neighbors(node, grid):

    row, col = node

    directions = [
        (-1, 0),  # up
        (1, 0),   # down
        (0, -1),  # left
        (0, 1)    # right
    ]

    neighbors = []

    for dr, dc in directions:

        r = row + dr
        c = col + dc

        if 0 <= r < len(grid) and 0 <= c < len(grid[0]):

            if not grid[r][c]["isWall"]:
                neighbors.append((r, c))

    return neighbors


# Reconstruct Path
def reconstruct_path(came_from, current):

    path = []

    while current in came_from:
        path.append(current)
        current = came_from[current]

    path.append(current)

    path.reverse()

    return path


# A* Algorithm
def astar(grid, start, goal):

    open_set = []

    heapq.heappush(open_set, (0, start))

    came_from = {}

    g_score = {
        start: 0
    }

    while open_set:

        current = heapq.heappop(open_set)[1]

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(current, grid):

            tentative_g_score = g_score[current] + 1

            if (
                neighbor not in g_score or
                tentative_g_score < g_score[neighbor]
            ):

                came_from[neighbor] = current

                g_score[neighbor] = tentative_g_score

                f_score = (
                    tentative_g_score +
                    heuristic(neighbor, goal)
                )

                heapq.heappush(
                    open_set,
                    (f_score, neighbor)
                )

    return []


# Home Route
@app.route("/")
def home():
    return "Maze Solver Backend Running"


# Solve Route
@app.route("/solve", methods=["POST"])
def solve():

    data = request.json

    grid = data["grid"]

    start = tuple(data["start"])

    goal = tuple(data["goal"])

    path = astar(grid, start, goal)

    return jsonify({
        "path": path
    })


# Run Server
if __name__ == "__main__":
    app.run(debug=True)