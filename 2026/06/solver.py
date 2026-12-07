import re
from collections import defaultdict
from random import choice


def create_grid_coords(neighbors):
    corners = {node for node, neigh in neighbors.items() if len(neigh) == 2}
    edges = {node for node, neigh in neighbors.items() if len(neigh) == 3}
    interior = {node for node, neigh in neighbors.items() if len(neigh) == 4}
    assert len(corners) == 4
    assert len(edges) % 4 == 0
    assert len(corners) + len(edges) + len(interior) == len(neighbors)

    side_length = len(edges) // 4 + 1
    assert side_length % 2 == 0

    nodes_to_coords = {}
    coords_to_nodes = {}
    origin = choice(list(corners))
    nodes_to_coords[origin] = (0, 0)
    coords_to_nodes[(0, 0)] = origin
    row = [origin]
    visited = {origin}
    row.append(choice(list(neighbors[origin])))
    visited.add(row[-1])
    nodes_to_coords[row[-1]] = (1, 0)
    coords_to_nodes[(1, 0)] = row[-1]
    for i in range(2, side_length + 1):
        neigh = next(v for v in neighbors[row[-1]] if (v in edges or v in corners) and v not in visited)
        row.append(neigh)
        visited.add(neigh)
        nodes_to_coords[neigh] = (i, 0)
        coords_to_nodes[(i, 0)] = neigh

    for j in range(1, side_length):
        row = [next(v for v in neighbors[row[0]] if v in edges and v not in visited)]
        visited.update(row)
        nodes_to_coords[row[0]] = (0, j)
        coords_to_nodes[(0, j)] = row[0]
        for i in range(1, side_length):
            neigh = next(v for v in neighbors[row[-1]] if v in interior and len(neighbors[v].intersection(visited)) == 2)
            row.append(neigh)
            visited.add(neigh)
            nodes_to_coords[neigh] = (i, j)
            coords_to_nodes[(i, j)] = neigh
        neigh = next(v for v in neighbors[row[-1]] if v in edges.difference(visited) and len(neighbors[v].intersection(visited)) == 2)
        row.append(neigh)
        visited.add(neigh)
        nodes_to_coords[neigh] = (side_length, j)
        coords_to_nodes[(side_length, j)] = neigh

    row = [next(v for v in neighbors[row[0]] if v in corners and v not in visited)]
    visited.update(row)
    nodes_to_coords[row[0]] = (0, side_length)
    coords_to_nodes[(0, side_length)] = row[0]
    for i in range(1, side_length):
        neigh = next(v for v in neighbors[row[-1]] if v in edges and len(neighbors[v].intersection(visited)) == 2)
        row.append(neigh)
        visited.add(neigh)
        nodes_to_coords[neigh] = (i, side_length)
        coords_to_nodes[(i, side_length)] = neigh
    neigh = next(v for v in neighbors[row[-1]] if v in corners.difference(visited))
    row.append(neigh)
    visited.add(neigh)
    nodes_to_coords[neigh] = (side_length, side_length)
    coords_to_nodes[(side_length, side_length)] = neigh

    return nodes_to_coords, coords_to_nodes, side_length

def move_grid_to_target_coords(neighbors, nodes_to_coords, coords_to_nodes, side_length, target_coords):
    x1, y1 = nodes_to_coords[1]
    x2, y2 = nodes_to_coords[2]
    x3, y3 = nodes_to_coords[3]
    u = (x2 - x1, y2 - y1)
    v = (x3 - x1, y3 - y1)

    x1, y1 = target_coords[1]
    x2, y2 = target_coords[2]
    x3, y3 = target_coords[3]
    a = (x2 - x1, y2 - y1)
    b = (x3 - x1, y3 - y1)

    if (u[0] * v[1] - u[1] * v[0]) * (a[0] * b[1] - a[1] * b[0]) < 0:
        # initial grid has the wrong orientation, let's flip it.
        for node in neighbors:
            x, y = nodes_to_coords[node]
            nodes_to_coords[node] = (y, x)
        coords_to_nodes.clear()
        for node, coords in coords_to_nodes.items():
            coords_to_nodes[coords] = node

    # step 1: translate so node 1 sits at the correct coordinates
    xs, ys = nodes_to_coords[1]
    xt, yt = target_coords[1]
    dx, dy = xt - xs, yt - ys
    for node in neighbors:
        x, y = nodes_to_coords[node]
        nodes_to_coords[node] = (x + dx, y + dy)
    coords_to_nodes.clear()
    for node, coords in coords_to_nodes.items():
        coords_to_nodes[coords] = node

    # step 2: rotate the grid so node 2 sits at the correct coordinates.
    # we know that only 0, 90 180 or 270 degree rotations are possible.
    x1, y1 = nodes_to_coords[1]
    x2, y2 = nodes_to_coords[2]
    u = (x2 - x1, y2 - y1)

    x1, y1 = target_coords[1]
    x2, y2 = target_coords[2]
    v = (x2 - x1, y2 - y1)
    if u == v:
        rotations = 0
    elif v[0] == -u[1] and v[1] == u[0]:
        rotations = 1
    elif v[0] == -u[0] and v[1] == -u[1]:
        rotations = 2
    elif v[0] == u[1] and v[1] == -u[0]:
        rotations = 3
    else:
        raise Exception

    for node in neighbors:
        x, y = nodes_to_coords[node]

        # translate so node 1 sits at the origin
        x -= nodes_to_coords[1][0]
        y -= nodes_to_coords[1][1]
        # rotate around the origin
        if rotations == 1:
            x, y = -y, x
        elif rotations == 2:
            x, y = -x, -y
        elif rotations == 3:
            x, y = y, -x
        # translate back
        x += nodes_to_coords[1][0]
        y += nodes_to_coords[1][1]

        nodes_to_coords[node] = (x, y)

    coords_to_nodes.clear()
    for node, coords in coords_to_nodes.items():
        coords_to_nodes[coords] = node

    assert all(nodes_to_coords[k] == target_coords[k] for k in [1, 2, 3])


def solve(filename):
    neighbors = defaultdict(set)
    with open(filename) as input_file:
        for line in input_file:
            line = line.strip()
            origin, *targets = map(int, re.split(r"[,-]", line))
            neighbors[origin].update(targets)
            for target in targets:
                neighbors[target].add(origin)

    nodes_to_coords, coords_to_nodes, side_length = create_grid_coords(neighbors)

    result_part_1 = coords_to_nodes[(side_length // 2, side_length // 2)]
    print(f"part 1: {result_part_1}")


    if filename == "sample.txt":
        target_coords = {
            1: (11,20),
            2: (10,22),
            3: (12,20),
        }
        target_node = 7
    else:
        target_coords = {
            1: (47,30),
            2: (29,59),
            3: (56,35),
        }
        target_node = 2026
    move_grid_to_target_coords(neighbors, nodes_to_coords, coords_to_nodes, side_length, target_coords)
    result_part_2 = ",".join(map(str, nodes_to_coords[target_node]))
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
