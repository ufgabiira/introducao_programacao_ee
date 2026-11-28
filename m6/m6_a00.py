q_lines, q_cols = map(int, input().split())

for i in range(1, q_lines+1):
    for j in range(1, q_cols+1):
        print(i*j, end=(" " if j != q_cols else "\n"))
