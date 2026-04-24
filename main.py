import imageio.v3 as imageio
import numpy as np
from collections import deque
import matplotlib.pyplot as plt


# -----------------------------------
# LOAD IMAGE
# -----------------------------------
def load_image(path):
    img = imageio.imread(path)

    # Convert to grayscale if needed
    if len(img.shape) == 3:
        img = img[:, :, 0]

    # Determine walkable pixels (auto-threshold)
    if np.mean(img) > 127:
        walkable = img < 128
    else:
        walkable = img > 128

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
# FIND PATH (FOR VISUALIZATION)
# -----------------------------------
def find_path(universe, start, end):
    if not is_valid(universe, start[0], start[1]):
        return None
    if not is_valid(universe, end[0], end[1]):
        return None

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
def save_path(image, path, filename="output_path.png"):
    vis = image.copy()

    for (x, y) in path:
        vis[y][x] = 128  # mark path

    plt.imsave(filename, vis, cmap='gray')


# -----------------------------------
# FIND CONNECTED COMPONENT
# (Guarantees valid start/end)
# -----------------------------------
def get_connected_component(universe):
    rows, cols = universe.shape
    visited = set()
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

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

                return component

    return None


# -----------------------------------
# TWO NON-INTERSECTING PATHS (BONUS)
# -----------------------------------
def find_two_paths(universe, start1, end1, start2, end2):
    path1 = find_path(universe, start1, end1)
    if not path1:
        return None, None

    temp = universe.copy()
    for (x, y) in path1:
        temp[y][x] = False

    path2 = find_path(temp, start2, end2)
    return path1, path2


# -----------------------------------
# MAIN
# -----------------------------------
if __name__ == "__main__":
    # Use bars.png for reliable demo
    img, walkable = load_image("bars.png")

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
                save_path(img, path)
                print("Saved: output_path.png")

    # Optional two-path demo (commented)
    """
    start1 = component[0]
    end1 = component[len(component)//2]
    start2 = component[10]
    end2 = component[-1]

    path1, path2 = find_two_paths(walkable, start1, end1, start2, end2)

    if path1 and path2:
        print("Two non-intersecting paths found")
    else:
        print("Could not find two paths")
    """