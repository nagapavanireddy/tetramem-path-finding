# Path Finding in a Binary Image

## Overview

This project checks whether there is a valid path between two points in a black-and-white image.
A valid path can only pass through black pixels and moves one step at a time (up, down, left, right).

## How it works

* The image is loaded and converted into a grid.
* Black pixels are treated as walkable, white pixels as blocked.
* I used Breadth-First Search (BFS) to explore the grid and check if the destination can be reached.
* A visited set is used to avoid revisiting the same pixels.

## Running the code

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Run:

```
python main.py
```

## Output

The program prints:

* `True` if a path exists
* `False` if no path is found

## Notes

* The function `path_exists()` works for any valid start and end coordinates.
* I included a sample test case in `main.py`.
* Additional test cases and input options are commented in the code for testing.

## Files

* `main.py` – main implementation
* `polygons.png` – sample input image
* `requirements.txt` – dependencies
