from collections import Counter
from itertools import product

PATTERN = "roygbv"


def solve(filename):
    with open(filename) as input_file:
        program = input_file.readline().strip()

    # create a lookup dictionary for all distances
    distances = {}
    for x, y in product(PATTERN, repeat=2):
        i = PATTERN.index(x)
        j = PATTERN.index(y)
        if i == j:
            k = len(PATTERN)
        else:
            k = (j - i) % len(PATTERN)
        distances[(x, y)] = k

    # part 1
    result_part_1 = 0
    x = "r"
    for y in program:
        k = distances[(x, y)]
        result_part_1 += k
        x = y
    print(f"part 1: {result_part_1}")

    # part 2
    counter = Counter(program)
    result_part_2 = 0
    x = "r"
    while counter:
        y = max(counter, key=lambda t: distances[(x, t)])
        result_part_2 += distances[(x, y)]
        x = y
        counter[x] -= 1
        if counter[x] == 0:
            del counter[x]
    print(f"part 2: {result_part_2}")


def main():
    for filename in [
        "sample.txt",
        "input.txt"
    ]:
        print(f"-- {filename} --")
        solve(filename)


if __name__ == "__main__":
    main()
