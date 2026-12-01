import math
from collections import Counter
from operator import itemgetter

def solve(filename):
    with open(filename) as input_file:
        container_ids = [line.strip() for line in input_file]

    counter = Counter(container_ids)
    ids_sorted_by_appearance = [int(id_) for id_, _ in sorted(counter.items(), key=itemgetter(1))]

    result_part_1 = math.prod(ids_sorted_by_appearance[-3:])
    print(f"part 1: {result_part_1}")


    result_part_2 = math.prod(ids_sorted_by_appearance[:3])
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
