phrase = input()
character = input()

sum = 0

for letter in phrase:
    if letter == character[0]:
        sum += 1

print(sum)