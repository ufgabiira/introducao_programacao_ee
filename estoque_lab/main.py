# Alunos:
#   - João Gabriel Ferreira Freire
#   - Vinicius Araújo
# Professor: Sergio Nathan

ESTOQUE = {}

def consulta(nome):
    item = ESTOQUE.get(nome)
    if item:
        return f"{item["saldo"]}"
    else:
         return "NAO CADASTRADO"

def entrada(nome, qtd):
    item = ESTOQUE.get(nome)
    if item:
        item["saldo"] += qtd
    else:
        ESTOQUE[nome] = {"saldo": qtd, "retiradas": 0}

def retirada(nome, qtd):
    item = ESTOQUE.get(nome)
    if item:
        if item["saldo"] >= qtd:
            item["saldo"] -= qtd
            item["retiradas"] += qtd
        else:
            return "SALDO INSUFICIENTE"
    else:
        return "NAO CADASTRADO"

def processar_comando(cmd):
    cmd = cmd.split()
    msg = None
    if cmd[0] == "CONSULTA":
        msg = consulta(cmd[1])
    elif cmd[0] == "ENTRADA":
        entrada(cmd[1], int(cmd[2]))
    elif cmd[0] == "RETIRADA":
        msg = retirada(cmd[1], int(cmd[2]))

    return msg

n = int(input())
comandos = []
for i in range(n):
    comandos.append(input())

for cmd in comandos:
    msg = processar_comando(cmd)
    if msg:
        print(msg)

print("RELATORIO")
for k in ESTOQUE:
    print(k, ESTOQUE[k]["saldo"], ESTOQUE[k]["retiradas"])
