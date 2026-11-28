def is_obstacle(direction, pos) -> bool:
    if direction.lower() == "right":
        return (pos[1]+1 >= q_cols) or (matrix[pos[0]][pos[1]+1] == 1)
    elif direction.lower() == "left":
        return (pos[1]-1 < 0) or (matrix[pos[0]][pos[1]-1] == 1)
    elif direction.lower() == "down":
        return (pos[0]+1 >= q_lines) or (matrix[pos[0]+1][pos[1]] == 1)
    elif direction.lower() == "up":
        return (pos[0]-1 < 0) or (matrix[pos[0]-1][pos[1]] == 1)
    else:
        return True

q_lines, q_cols = map(int, input().split())

matrix = []
for i in range(q_lines):
    matrix.append(list(map(int, input().split())))
    matrix[i] = matrix[i][:q_cols]

movement = input()

pos = [0,0]
for command in movement:
    if (command == 'D') and (not is_obstacle("right", pos)):
        pos[1] += 1
    elif (command == 'E') and (not is_obstacle("left", pos)):
        pos[1] -= 1
    elif (command == 'B') and (not is_obstacle("down", pos)):
        pos[0] += 1
    elif (command == 'C') and (not is_obstacle("up", pos)):
        pos[0] -= 1

print(*pos)
