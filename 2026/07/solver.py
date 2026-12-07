import re
import sympy as sp


def solve(filename):
    is_at = []
    is_from = []
    is_between = []
    all_nodes = set()
    with open(filename) as input_file:
        for line in input_file:
            line = line.strip()
            if "at" in line:
                node, coords = line.split(" is at ")
                coords = tuple(map(int, coords.split(",")))
                is_at.append((node, coords))
                all_nodes.add(node)
            elif "from" in line:
                node, delta, target = re.split(r" is | from ", line)
                dx, dy = map(lambda t: int(t[1:]) if t.startswith("+") else -int(t[1:]),delta.split(","))
                is_from.append((node, target, (dx, dy)))
                all_nodes.update({node, target})
            else:
                node, target1, target2 = re.split(r" is between | and ", line)
                is_between.append((node, target1, target2))
                all_nodes.update({node, target1, target2})

    all_nodes = list(all_nodes)
    all_node_indexes = {node: i for i, node in enumerate(all_nodes)}
    symbols_x = [sp.symbols(f"{node}_x") for node in all_nodes]
    symbols_y = [sp.symbols(f"{node}_y") for node in all_nodes]
    node_to_symbols_x = {node: symbol_x for node, symbol_x in zip(all_nodes, symbols_x)}
    node_to_symbols_y = {node: symbol_y for node, symbol_y in zip(all_nodes, symbols_y)}

    equations = []
    for node, (x, y) in is_at:
        equations.extend([node_to_symbols_x[node] - x, node_to_symbols_y[node] - y])
    for (node, target, (dx, dy)) in is_from:
        equations.extend(
            [
                node_to_symbols_x[target] + dx - node_to_symbols_x[node],
                node_to_symbols_y[target] + dy - node_to_symbols_y[node],
            ]
        )
    for node, target1, target2 in is_between:
        equations.extend(
            [
                node_to_symbols_x[target1] + node_to_symbols_x[target2] - 2 * node_to_symbols_x[node],
                node_to_symbols_y[target1] + node_to_symbols_y[target2] - 2 * node_to_symbols_y[node],
            ]
        )

    sol, = sp.linsolve(equations, symbols_x + symbols_y)

    i = all_node_indexes["SHOVEL"]
    result_part_1 = f"{sol[i]},{sol[len(all_nodes) + i]}"
    print(f"part 1: {result_part_1}")

    if filename == "input.txt":
        i = all_node_indexes["X"]
        result_part_2 = f"{sol[i]},{sol[len(all_nodes) + i]}"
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
