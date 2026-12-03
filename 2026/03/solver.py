def solve(filename):
    with open(filename) as input_file:
        grid = [line.strip() for line in input_file]

    result_part_1 = 0
    result_part_2 = 0
    for i in range(len(grid) - 1):
        for j in range(len(grid[i]) - 1):
            for k in range(1, min(len(grid) - i, len(grid[i]) - j)):
                # without rotation
                if grid[i][j]== grid[i][j + k] == grid[i + k][j + k] == grid[i + k][j]  == "#":
                    result_part_1 += 1
                # with rotation
                for r in range(k):
                    if grid[i][j + r] == grid[i + r][j + k] == grid[i + k][j + k - r] == grid[i + k - r][j] == "#":
                        result_part_2 += 1

    print(f"part 1: {result_part_1}")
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
