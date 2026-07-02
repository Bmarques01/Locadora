from filme import Filme
from locadora import Locadora


locadora = Locadora()

while True:
    print("\n===== LOCADORA =====")
    print("1 - Cadastrar filme")
    print("2 - Listar filmes")
    print("3 - Procurar filme")
    print("4 - Alugar filme")
    print("5 - Devolver filme")
    print("6 - Remover filme")
    print("7 - Estatísticas")
    print("8 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        titulo = input("Título: ")
        diretor = input("Diretor: ")
        ano = int(input("Ano: "))
        codigo = input("Código: ")

        filme = Filme(titulo, diretor, ano, codigo)

        locadora.cadastrar(filme)

    elif opcao == 2:
        locadora.listar()

    elif opcao == 3:
        titulo = input("Digite o título: ")
        locadora.procurar(titulo)

    elif opcao == 4:
        codigo = input("Digite o código do filme: ")
        locadora.alugar(codigo)

    elif opcao == 5:
        codigo = input("Digite o código do filme: ")
        locadora.devolver(codigo)

    elif opcao == 6:
        codigo = input("Digite o código do filme: ")
        locadora.remover(codigo)

    elif opcao == 7:
        locadora.estatisticas()

    elif opcao == 8:
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")
