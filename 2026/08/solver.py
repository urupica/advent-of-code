from math import isqrt


def get_letter_at_position(seed, n):
    """character at 1-indexed position n of the extended string."""
    l = len(seed)
    while n > l:
        m = n - l  # how far past the seed we are
        k = (isqrt(8 * m + 1) - 1) // 2  # largest k with k(k+1)/2 <= m
        if k * (k + 1) // 2 < m:
            k += 1
        j = n - (l + (k - 1) * k // 2)  # offset inside that block, 1..k
        n = 2 * k - j
    return seed[n - 1]


def solve(filename):
    with open(filename) as input_file:
        seed = input_file.readline().strip().replace("Seed: ", "")
        password_start = int(input_file.readline().strip().replace("Password start: ", ""))
        password_length = int(input_file.readline().strip().replace("Password length: ", ""))

    result_part_1 = ""
    for n in range(password_start, password_start + password_length):
        result_part_1 += get_letter_at_position(seed, n)
    print(f"part 1: {result_part_1}")

    password_start += 100_000_000_000_000
    result_part_2 = ""
    for n in range(password_start, password_start + password_length):
        result_part_2 += get_letter_at_position(seed, n)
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
