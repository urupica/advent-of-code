from itertools import count

def get_solution_length(barcode):
    return next(
        length
        for length in count(1)
        # check if there is at most one color in slots k + n * length
        if all(len(set(barcode[k::length]) - {"?"}) <= 1 for k in range(length))
    )


def solve(filename):
    with open(filename) as input_file:
        barcodes = [line.strip() for line in input_file]

    result_part_1 = sum(get_solution_length(barcode) for barcode in barcodes)
    print(f"part 1: {result_part_1}")

    long_barcode = "".join(barcodes)
    result_part_2 = get_solution_length(long_barcode)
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
