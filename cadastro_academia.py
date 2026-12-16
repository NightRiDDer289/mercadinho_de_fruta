academia = "Pano Bianco"
matricula = 0
alunos = []


planos = {
    "1": "mensal",
    "2": "trimestral",
    "3": "anual"
}

modalidades = {
    "1": "musculação",
    "2": "spinning",
    "3": "yoga",
    "4": "dança"
}

def cadastrar():
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    matricula = len(alunos) +1

    print("Planos da academia: ", planos)

    plano = input("Escolha o plano:  ")
    print("Modalidades da academia: ", modalidades)

    modalidade = input("Escolha a modalidade: ")

    # Nome Idade Plano e Modalidade

    aluno = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade,
        "plano": planos[plano],
        "modalidade": modalidades[modalidade]
    }

    print(aluno)
    alunos.append(aluno)


def buscarAluno():
    matricula = int(input("Digite a matrícula: "))

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print(f"Matrícula: {aluno['matricula']}")
            print(f"Nome: {aluno['nome']}")
            print(f"Idade: {aluno['idade']}")
            print(f"Plano: {aluno['plano']}")
            print(f"Modalidade: {aluno['modalidade']}")
            break
    else:
        print("Aluno não encontrado.")



# cadastrar()
# buscarAluno()



def menu():
    opcao = ""

    while opcao != "0":

        print(f"=== Academia {academia} ===")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar aluno")
        print("4 - Editar aluno")
        print("5 - Deletar aluno")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            ...
        elif opcao == "3":
            buscarAluno()
        elif opcao == "4":
            ...
        elif opcao == "5":
            ...

menu()