q_lines, q_cols = map(int, input().split())

matrix:list[list[int]] = []
pos = []
for i in range(q_lines):
    matrix.append(list(map(int, input().split())))
    matrix[i] = matrix[i][:q_cols]
    for j in range(q_cols):
        if matrix[i][j] == 1:
            pos.append([i, j])

for i in range(len(pos)):
    print(*pos[i])
