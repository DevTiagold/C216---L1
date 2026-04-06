# Lista que armazena os alunos
alunos = []

# Dicionário para controlar sequência de matrícula por curso
contador_matriculas = {}


# -------------------------
# Função para gerar matrícula
# -------------------------
def gerar_matricula(curso):
    if curso not in contador_matriculas:
        contador_matriculas[curso] = 1
    else:
        contador_matriculas[curso] += 1

    return f"{curso}{contador_matriculas[curso]}"


# -------------------------
# CREATE - Cadastrar aluno
# -------------------------
def cadastrar_aluno():
    nome = input("Digite o nome: ")
    email = input("Digite o email: ")
    curso = input("Digite o curso (GES, GEC, GET, GEP...): ").upper()

    matricula = gerar_matricula(curso)

    aluno = {
        "nome": nome,
        "email": email,
        "curso": curso,
        "matricula": matricula
    }

    alunos.append(aluno)

    print(f"\nAluno cadastrado com sucesso! Matrícula: {matricula}\n")


# -------------------------
# READ - Listar alunos
# -------------------------
def listar_alunos():
    if not alunos:
        print("\nNenhum aluno cadastrado.\n")
        return

    print("\nLista de alunos:")
    for aluno in alunos:
        print(f"Matrícula: {aluno['matricula']}")
        print(f"Nome: {aluno['nome']}")
        print(f"Email: {aluno['email']}")
        print(f"Curso: {aluno['curso']}")
        print("-" * 20)
    print()


# -------------------------
# UPDATE - Atualizar aluno
# -------------------------
def atualizar_aluno():
    matricula = input("Digite a matrícula do aluno: ")

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("Aluno encontrado!")

            aluno["nome"] = input("Novo nome: ")
            aluno["email"] = input("Novo email: ")

            print("Dados atualizados com sucesso!\n")
            return

    print("Aluno não encontrado.\n")


# -------------------------
# DELETE - Remover aluno
# -------------------------
def remover_aluno():
    matricula = input("Digite a matrícula do aluno: ")

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            alunos.remove(aluno)
            print("Aluno removido com sucesso!\n")
            return

    print("Aluno não encontrado.\n")


# -------------------------
# MENU
# -------------------------
def menu():
    while True:
        print("=== SISTEMA DE ALUNOS ===")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Atualizar aluno")
        print("4 - Remover aluno")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            atualizar_aluno()
        elif opcao == "4":
            remover_aluno()
        elif opcao == "5":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!\n")


# Executar programa
menu()