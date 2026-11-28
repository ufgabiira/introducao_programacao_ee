q_lines, q_cols = map(int, input().split())

matrix:list[list[int]] = []
for i in range(q_lines):
    matrix.append(list(map(int, input().split())))
    matrix[i] = matrix[i][:q_cols]

sums = []
for j in range(q_cols):
    sum = 0
    for i in range(q_lines):
        sum += matrix[i][j]
    sums.append(sum)

print(*sums)
