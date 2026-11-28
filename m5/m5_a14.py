word_list = input().split()

long_word = ""
for word in word_list:
    if len(word) > len(long_word):
        long_word = word

print(long_word)
