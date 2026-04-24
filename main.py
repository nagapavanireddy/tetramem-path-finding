import imageio.v3 as imageio
import numpy as np
from collections import deque
import matplotlib.pyplot as plt


# -----------------------------------
# LOAD IMAGE
# -----------------------------------
def load_image(path):
    img = imageio.imread(path)

    # convert to grayscale if needed
    if len(img.shape) == 3:
        img = img[:, :, 0]

    # threshold (adjust if needed)
    walkable = img < 128
    return img, walkable


# -----------------------------------
# VALIDITY CHECK
# -----------------------------------
def is_valid(universe, x, y):
    rows, cols = universe.shape
    return 0 <= x < cols and 0 <= y < rows and universe[y][x]


# -----------------------------------
# BFS: CHECK PATH EXISTS
# -----------------------------------
def path_exists(universe, start_x, start_y, end_x, end_y):
    if not is_valid(universe, start_x, start_y):
        return False
    if not is_valid(universe, end_x, end_y):
        return False

    queue = deque([(start_x, start_y)])
    visited = set([(start_x, start_y)])

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        x, y = queue.popleft()

        if (x, y) == (end_x, end_y):
            return True

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if is_valid(universe, nx, ny) and (nx, ny) not in visited:
                queue.append((nx, ny))
                visited.add((nx, ny))

    return False


# -----------------------------------
# FIND PATH
# -----------------------------------
def find_path(universe, start, end):
    queue = deque([(start, [start])])
    visited = set([start])

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) == end:
            return path

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if is_valid(universe, nx, ny) and (nx, ny) not in visited:
                queue.append(((nx, ny), path + [(nx, ny)]))
                visited.add((nx, ny))

    return None


# -----------------------------------
# SAVE PATH IMAGE
# -----------------------------------
def save_path_image(image, path, filename):
    vis = image.copy()

    for (x, y) in path:
        vis[y][x] = 128

    plt.imsave(filename, vis, cmap='gray')


# -----------------------------------
# FIND CONNECTED COMPONENT (NO SIZE LIMIT)
# -----------------------------------
def get_connected_component(universe):
    rows, cols = universe.shape
    visited = set()

    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    for y in range(rows):
        for x in range(cols):
            if universe[y][x] and (x, y) not in visited:

                queue = deque([(x, y)])
                component = [(x, y)]
                visited.add((x, y))

                while queue:
                    cx, cy = queue.popleft()

                    for dx, dy in directions:
                        nx, ny = cx + dx, cy + dy
                        if (0 <= nx < cols and 0 <= ny < rows and
                            universe[ny][nx] and (nx, ny) not in visited):

                            queue.append((nx, ny))
                            visited.add((nx, ny))
                            component.append((nx, ny))

                return component  # no size restriction

    return None


# -----------------------------------
# MAIN
# -----------------------------------
if __name__ == "__main__":
    # 👉 CHANGE IMAGE HERE
    img, walkable = load_image("bars.png")  # or "polygons.png"

    component = get_connected_component(walkable)

    if component is None:
        print("No valid region found")
    else:
        start = component[0]
        end = component[-1]

        print("Start:", start, "End:", end)

        result = path_exists(walkable, start[0], start[1], end[0], end[1])
        print("Path Exists:", result)

        if result:
            path = find_path(walkable, start, end)
            if path:
                save_path_image(img, path, "output_path.png")
                print("Saved: output_path.png")