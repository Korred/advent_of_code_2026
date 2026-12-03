Coordinate = tuple[int, int]


def extract_trees(grid: list[str]) -> set[Coordinate]:
    return {
        (x, y)
        for y, row in enumerate(grid)
        for x, cell in enumerate(row)
        if cell == "#"
    }


def count_squares(trees: set[Coordinate]) -> int:
    count = 0
    for x1, y1 in trees:
        for x2, y2 in trees:
            if x1 > x2 or y1 >= y2:
                continue
            dx, dy = x2 - x1, y2 - y1
            third = (x1 - dy, y1 + dx)
            fourth = (x2 - dy, y2 + dx)
            if third in trees and fourth in trees:
                count += 1
    return count


with open("input.txt") as f:
    grid = [line.strip() for line in f]

trees = extract_trees(grid)
print(count_squares(trees))
