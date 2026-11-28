q_lines, q_cols = map(int, input().split())

matrix = []
big = [False, 0, 0]
for i in range(q_lines):
    matrix.append(list(map(int, input().split())))
    matrix[i] = matrix[i][:q_cols]
    for j in range(q_cols):
        if not big[0] or matrix[i][j] > big[0]:
            big[0] = matrix[i][j]
            big[1], big[2] = i, j

print(*big)
