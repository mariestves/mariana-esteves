# Aula 10 - Sistema de Cadastro de Alunos

# Lista para armazenar os alunos
alunos = []

# Função para mostrar o menu
def mostrar_menu():
    print("\n===== Sistema de Cadastro de Alunos =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Contar alunos cadastrados")
    print("4 - Encerrar")
    print("=========================================")

# Loop principal
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome do aluno: ")
        alunos.append(nome)
        print(f"✅ {nome} foi cadastrado com sucesso!")

    elif opcao == "2":
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado ainda.")
        else:
            print("\n📋 Lista de Alunos:")
            for i, aluno in enumerate(alunos, start=1):
                print(f"{i}. {aluno}")

    elif opcao == "3":
        print(f"👥 Total de alunos cadastrados: {len(alunos)}")

    elif opcao == "4":
        print("👋 Encerrando o sistema... Até logo!")
        break

    else:
        print("⚠️ Opção inválida. Tente novamente.")
