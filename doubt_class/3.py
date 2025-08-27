n = 5  # number of rows

for i in range(1, n + 1):
    num = 1
    row = []
    for j in range(i):
        row.append(str(num))
        num += 2
        if j != i - 1:
            row.append("*")
    print("".join(row))