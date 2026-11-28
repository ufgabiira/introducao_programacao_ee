q_lines, q_cols = map(int, input().split())

matrix:list[list[int]] = []
sums = []
for i in range(q_lines):
    matrix.append(list(map(int, input().split())))
    matrix[i] = matrix[i][:q_cols]
    sums.append(sum(matrix[i]))

for s in sums:
    print(s)
