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


cadastrar()
cadastrar()