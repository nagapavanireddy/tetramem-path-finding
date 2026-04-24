import imageio.v3 as imageio
import numpy as np
from collections import deque
import matplotlib.pyplot as plt
# LOAD IMAGE
def load_image(path):
    img = imageio.imread(path)

    # Convert to grayscale if needed
    if len(img.shape) == 3:
        img = img[:, :, 0]

    # Black pixels (walkable)
    walkable = img < 128

    return img, walkable
# VALIDITY CHECK
def is_valid(universe, x, y):
    rows, cols = universe.shape
    return 0 <= x < cols and 0 <= y < rows and universe[y][x]
# BFS: CHECK PATH EXISTS
def path_exists(universe, start_x, start_y, end_x, end_y):
    """
    Returns True if a path exists between start and end
    using only black pixels, otherwise False.
    """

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
# FIND ACTUAL PATH (BONUS)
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
# VISUALIZATION (BONUS)

    vis = image.copy()

    for (x, y) in path:
        vis[y][x] = 128  # mark path

    plt.imshow(vis, cmap='gray')
    plt.title("Path Visualization")
    plt.show()

# OPTIONAL: TWO NON-INTERSECTING PATHS
def find_two_paths(universe, start1, end1, start2, end2):
    path1 = find_path(universe, start1, end1)
    if not path1:
        return None, None

    temp = universe.copy()
    for (x, y) in path1:
        temp[y][x] = False

    path2 = find_path(temp, start2, end2)
    return path1, path2

# MAIN FUNCTION
if __name__ == "__main__":
    img, walkable = load_image("polygons.png")
    print(path_exists(walkable, 10, 10, 150, 150))

# Additional test cases (debugging)
""" test_cases = [
    (10, 10, 150, 150),
    (5, 5, 50, 50),
    (0, 0, 100, 100),
 ]

for sx, sy, ex, ey in test_cases:
    print(path_exists(walkable, sx, sy, ex, ey))
"""

# Custom input (optional)
"""
start_x = int(input("Enter start x: "))
start_y = int(input("Enter start y: "))
end_x = int(input("Enter end x: "))
end_y = int(input("Enter end y: "))
print(path_exists(walkable, start_x, start_y, end_x, end_y)) """