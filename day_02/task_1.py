DISTANCES = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

with open("input.txt", "r") as f:
    program = f.read().strip()


def get_dist(current: str, target: str) -> int:
    return (DISTANCES[target] - DISTANCES[current] - 1) % len(DISTANCES) + 1


distance = 0
current = "r"
for step in program:
    distance += get_dist(current, step)
    current = step


print(distance)
