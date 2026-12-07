#!/usr/bin/python3

from sympy import symbols, Eq, linsolve

filename = "input.txt"

with open(filename) as f:
    lines = [line.split() for line in f if line.strip()]

# Recueille tous les noms : ceux définis à gauche et ceux référencés.
labels = set()
for p in lines:
    labels.add(p[0])

    if "from" in p:
        labels.add(p[4])
    elif "between" in p:
        labels.add(p[3])
        labels.add(p[5])

labels = sorted(labels)

# Deux inconnues par emplacement : x et y.
vars_by_label = {
    label: symbols(f"x_{i} y_{i}")
    for i, label in enumerate(labels)
}
variables = [v for label in labels for v in vars_by_label[label]]

equations = []

for p in lines:
    label = p[0]
    x, y = vars_by_label[label]

    if "at" in p:
        px, py = map(int, p[3].split(","))
        equations += [Eq(x, px), Eq(y, py)]

    elif "from" in p:
        dx, dy = map(int, p[2].split(","))
        rx, ry = vars_by_label[p[4]]
        equations += [Eq(x, rx + dx), Eq(y, ry + dy)]

    elif "between" in p:
        ax, ay = vars_by_label[p[3]]
        bx, by = vars_by_label[p[5]]
        equations += [Eq(2 * x, ax + bx), Eq(2 * y, ay + by)]

solutions = list(linsolve(equations, variables))

if not solutions:
    raise ValueError("Les instructions sont contradictoires.")

solution = solutions[0]
x_index = variables.index(vars_by_label["X"][0])
y_index = variables.index(vars_by_label["X"][1])
x, y = solution[x_index], solution[y_index]

if x.free_symbols or y.free_symbols:
    print("La position de X n'est pas déterminée de façon unique :", x, y)
else:
    print(f"X = {x},{y}")

