original = input()
desloc = int(input())

alpha = "abcdefghijklmnopqrstuvwxyz"

def cesar_cipher(phrase, k):
    original = list(phrase)
    ciphered = []
    for c in original:
        if c.isalpha():
            origin_char_index = alpha.index(c.lower())
            cipher_char_index = (origin_char_index + k) - len(alpha)
            ciphered.append(
                alpha[cipher_char_index] if c.islower() else alpha[cipher_char_index].upper())
        else:
            ciphered.append(c)
    return "".join(ciphered)

print(cesar_cipher(original, desloc))
