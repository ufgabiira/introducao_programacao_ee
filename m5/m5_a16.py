q_lines, q_columns = map(int, input().split())
q_lines += 1

data = []
w_columns = [] # max width for each column
for i in range(q_lines):
    data.append(input().split(',')) # insert headers on fist loop
    for j in range(q_columns):
        if (i == 0):
            w_columns.append(len(data[i][j]))
        else:
            w_columns[j] = max(len(data[i][j]), w_columns[j])

for i in range(q_lines):
    if i == 1:
        for j in range(q_columns):
            print('-'*w_columns[j], end='')
            print("-+-", end='') if j < q_columns-1 else print()
    for j in range(q_columns):
        print(data[i][j].ljust(w_columns[j]), end='')
        print(" | ", end='') if j < q_columns-1 else print()
