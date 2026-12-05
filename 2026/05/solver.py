from itertools import chain, product


def press_button(button, number):
    if "*" in button:
        return number * int(button[2])
    if "/" in button:
        return number // int(button[2])
    if "->" in button:
        mapping = {button[1]: button[4]}
        return int("".join(map(lambda t: mapping.get(t, t), str(number))))
    if button == "[oct]":
        return int(format(number, "o"))
    if button == "[bksp]":
        if len(str(number)) == 1:
            return 0
        return int(str(number)[:-1])
    return int(str(number) + button[1])



def solve(filename):
    with open(filename) as input_file:
        buttons = input_file.readline().strip().split()

    numbers = set()
    for combination in chain.from_iterable(product(buttons, repeat=k) for k in range(4)):
        number = 0
        for button in combination:
            number = press_button(button, number)
        numbers.add(number)
    result_part_1 = sum(numbers)
    print(f"part 1: {result_part_1}")

    pool = [0]
    visited = set()
    while pool:
        number = pool.pop()
        if number in visited:
            continue
        visited.add(number)
        for button in buttons:
            number_next = press_button(button, number)
            if len(str(number_next)) > 4 or number_next in visited:
                continue
            pool.append(number_next)
    result_part_2 = sum(visited)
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
