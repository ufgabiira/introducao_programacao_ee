# Aluno: João Gabriel Ferreira Freire
# Matrícula: 20260005463
# Turma: T02 (2026.2) - Prof. SERGIO NATAN SILVA


def classificar_sensor(valor:int) -> str:
    if valor in range(51):
        return "BOA"
    elif valor in range(51, 101):
        return "MODERADA"
    elif valor > 100:
        return "RUIM"
    else:
        return "VALOR INVÁLIDO"


def analisar_zona(matriz:list[list[int]], linha:int) -> None:
    somatorio = sum(matriz[linha])
    media = somatorio / 4
    msg = ""

    if media > 80:
        msg = "ALERTA VERMELHO"
    elif max(matriz[linha]) > 120:
        msg = "PICO ISOLADO DETECTADO"
    else:
        msg = "SITUACAO NORMAL"

    print(f"ZONA {linha}: {msg} (Media: {media:.2f})")


matriz = []
l_colunas = []
classificacao_sensores = []
for i in range(4):
    matriz.append(list(map(int, input().split())))
    matriz[i] = matriz[i][:4] # forçar limite na quantidade de colunas
    classificacao_sensores.append(list(map(classificar_sensor, matriz[i])))
    for j in range(4):
        if (i == 0):
            l_colunas.append(len(classificacao_sensores[i][j]))
        else:
            l_colunas[j] = max(len(classificacao_sensores[i][j]), l_colunas[j])

# Lógica usada no exercício M5.A16 para impressão de tabela formatada
for i in range(4):
    if i == 0:
        for j in range(4):
            print('-'*l_colunas[j], end='')
            print("---", end='') if j < 3 else print()
    for j in range(4):
        print(classificacao_sensores[i][j].ljust(l_colunas[j]), end='')
        print(" | ", end='') if j < 3 else print()
for j in range(4):
    print('-'*l_colunas[j], end='')
    print("---", end='') if j < 3 else print()

print()

for i in range(4):
    analisar_zona(matriz, i)
