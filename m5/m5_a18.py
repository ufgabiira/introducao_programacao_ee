word = input()

result = ""
i = 0
while i < len(word):
    if word[-1] == word[-2] and i == len(word)-1:
        break
    result += word[i]
    count = 0
    for j in range(i, len(word)):
        if word[i] == word[j]:
            count += 1
            if j < len(word)-1:
                continue
        result += str(count)
        i = (j if i != j else len(word))
        break

print(result)
