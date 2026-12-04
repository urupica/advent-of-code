def get_solution_length(barcode):
    length = 1
    while True:
        result = ["?"] * length
        valid = True
        for i, color in enumerate(barcode):
            if color == "?":
                continue

            j = i % length
            if result[j] == "?":
                result[j] = color
            elif result[j] != color:
                valid = False
                break

        if valid:
            return length

        length += 1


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
