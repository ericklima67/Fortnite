def cadastrar_aluno(alunos):
    print("\n--- CADASTRO DE ALUNO ---")

    nome = input("Nome: ").strip().title()
    idade = input("Idade: ").strip()
    turma = input("Turma: ").strip().upper()
    contato = input("Contato: ").strip()
    matricula = input("Matrícula: ").strip()

    if nome == "" or idade == "" or turma == "" or contato == "" or matricula == "":
        print("Preencha todos os campos!")
        return

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("Matrícula já cadastrada!")
            return

    aluno = {
        "nome": nome,
        "idade": idade,
        "turma": turma,
        "contato": contato,
        "matricula": matricula
    }

    alunos.append(aluno)

    print("Aluno cadastrado com sucesso!")


alunos = []

while True:
    cadastrar_aluno(alunos)

    continuar = input("Deseja cadastrar outro aluno? (S/N): ").upper()

    if continuar != "S":
        break
