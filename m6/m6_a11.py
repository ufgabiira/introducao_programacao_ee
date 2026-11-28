q_lines, q_cols = map(int, input().split())

matrix = []
biggest_sum = ""
line_index = 0
for i in range(q_lines):
    matrix.append(list(map(int, input().split())))
    matrix[i] = matrix[i][:q_cols]

    line_sum = sum(matrix[i])
    if biggest_sum == "" or line_sum > biggest_sum:
        biggest_sum = line_sum
        line_index = i

print(line_index)
