q_lines, q_cols = map(int, input().split())

matrix:list[list[int]] = []
sum = 0
for i in range(q_lines):
    matrix.append(list(map(int, input().split())))
    matrix[i] = matrix[i][:q_cols]
    for j in range(q_cols):
        sum += 1 if matrix[i][j] == 1 else 0

print(sum)
