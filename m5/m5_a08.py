pt_vowels = ['a', 'e', 'i', 'o', 'u']

phrase = input()
sum = 0

for letter in phrase:
    if letter.lower() in pt_vowels:
        sum += 1

print(sum)