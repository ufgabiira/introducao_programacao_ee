string = input().lower()
print("Sim" if string == string[-1::-1] else "Nao")
