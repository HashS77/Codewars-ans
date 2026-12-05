def tower_builder(n_floors):
    tower = []
    for r in range(n_floors):
        row = ""
        for c in range(2 * n_floors - 1):
            if abs(c - (n_floors - 1)) <= r:
                row += "*"
            else:
                row += " "
        tower.append(row)
    return tower
​