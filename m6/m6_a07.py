n = int(input())

main = 0
secondary = 0
for i in range(n):
    line = list(map(int, input().split()))
    for j in range(n):
        if i - j == 0:
            main += line[j]
        if i + j == n - 1:
            secondary += line[j]

print(main, secondary)
