s = input()
k = int(input())

def rotac_str(string:str , amount:int):
    rotated_list = list(string)

    for i in range(amount):
        rotated_list.insert(0, rotated_list[-1])
        rotated_list.pop()

    return "".join(rotated_list)

print(rotac_str(s, k))
