from math import isfinite

def menu():
    return input("""
[d] Depositar
[s] Sacar
[e] Extrato
[u] Criar usuário
[c] Criar conta
[lu] Listar usuários
[l] Listar contas
[q] Sair
=> """).strip().lower()

def ler_valor(mensagem):
    try:
        valor = float(input(mensagem).replace(",", "."))

        if isfinite(valor):
            return valor

    except ValueError:
        pass

    print("Valor inválido. Informe um número finito.")
    return None

def depositar(saldo, valor, extrato, /):
    if not isfinite(valor) or valor <= 0:
        print("Operação falhou! O valor informado é inválido.")
        return saldo, extrato

    saldo += valor
    extrato += f"Depósito: R$ {valor:.2f}\n"

    print("Depósito realizado com sucesso!")
    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    if not isfinite(valor) or valor <= 0:
        print("Operação falhou! O valor informado é inválido.")

    elif valor > saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif valor > limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif numero_saques >= limite_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    else:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1

        print("Saque realizado com sucesso!")

    return saldo, extrato, numero_saques

def exibir_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print(extrato if extrato else "Não foram realizadas movimentações.")
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("=========================================")

def normalizar_cpf(cpf):
    return "".join(
        caractere for caractere in cpf
        if caractere in "0123456789"
    )

def buscar_usuario(cpf, usuarios):
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            return usuario

    return None

def criar_usuario(usuarios):
    cpf = normalizar_cpf(input("Informe o CPF: "))

    if len(cpf) != 11:
        print("O CPF deve conter 11 números.")
        return

    if buscar_usuario(cpf, usuarios) is not None:
        print("Já existe um usuário com esse CPF.")
        return

    nome = input("Nome completo: ").strip()
    nascimento = input("Data de nascimento (dd/mm/aaaa): ").strip()
    endereco = input(
        "Endereço (logradouro, nro - bairro - cidade/UF): "
    ).strip()

    usuarios.append({
        "nome": nome,
        "data_nascimento": nascimento,
        "cpf": cpf,
        "endereco": endereco,
    })

    print("Usuário criado com sucesso!")

def criar_conta(agencia, usuarios, contas):
    cpf = normalizar_cpf(input("CPF do titular: "))
    usuario = buscar_usuario(cpf, usuarios)

    if usuario is None:
        print("Usuário não encontrado. Cadastre-o primeiro.")
        return

    conta = {
        "agencia": agencia,
        "numero": len(contas) + 1,
        "usuario": usuario,
        "saldo": 0.0,
        "extrato": "",
        "numero_saques": 0,
    }

    contas.append(conta)

    print(f"Conta {conta['numero']} criada com sucesso!")


def listar_usuarios(usuarios):
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return

    print("\n================ USUÁRIOS ================")

    for usuario in usuarios:
        print(f"Nome: {usuario['nome']} | CPF: {usuario['cpf']}")

    print("==========================================")


def listar_contas(contas):
    if not contas:
        print("Nenhuma conta cadastrada.")
        return

    for conta in contas:
        print(
            f"Agência: {conta['agencia']} | "
            f"Conta: {conta['numero']} | "
            f"Titular: {conta['usuario']['nome']}"
        )

def selecionar_conta(contas):
    if not contas:
        print("Cadastre um usuário e uma conta primeiro.")
        return None

    try:
        numero = int(input("Número da conta: "))

    except ValueError:
        print("Número de conta inválido.")
        return None

    for conta in contas:
        if conta["numero"] == numero:
            return conta

    print("Conta não encontrada.")
    return None

def main():
    AGENCIA = "0001"
    LIMITE_SAQUE = 500
    LIMITE_SAQUES = 3

    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "q":
            break

        elif opcao == "u":
            criar_usuario(usuarios)

        elif opcao == "c":
            criar_conta(AGENCIA, usuarios, contas)
        
        elif opcao == "lu":
            listar_usuarios(usuarios)

        elif opcao == "l":
            listar_contas(contas)

        elif opcao in ("d", "s", "e"):
            conta = selecionar_conta(contas)

            if conta is None:
                continue

            if opcao == "e":
                exibir_extrato(
                    conta["saldo"],
                    extrato=conta["extrato"],
                )
                continue

            valor = ler_valor("Informe o valor: ")

            if valor is None:
                continue

            if opcao == "d":
                conta["saldo"], conta["extrato"] = depositar(
                    conta["saldo"],
                    valor,
                    conta["extrato"],
                )

            else:
                saldo, extrato, numero_saques = sacar(
                    saldo=conta["saldo"],
                    valor=valor,
                    extrato=conta["extrato"],
                    limite=LIMITE_SAQUE,
                    numero_saques=conta["numero_saques"],
                    limite_saques=LIMITE_SAQUES,
                )

                conta["saldo"] = saldo
                conta["extrato"] = extrato
                conta["numero_saques"] = numero_saques

        else:
            print("Operação inválida. Selecione novamente.")

if __name__ == "__main__":
    main()
