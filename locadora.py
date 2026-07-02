class Locadora:
    def __init__(self):
        self.filmes = []

    def cadastrar(self, filme):
        for f in self.filmes:
            if f.codigo == filme.codigo:
                print("Já existe um filme com esse código.")
                return

        self.filmes.append(filme)
        print("Filme cadastrado com sucesso.")

    def listar(self):
        if len(self.filmes) == 0:
            print("Nenhum filme cadastrado.")
            return

        for filme in self.filmes:
            filme.exibir()

    def procurar(self, titulo):
        for filme in self.filmes:
            if filme.titulo.lower() == titulo.lower():
                filme.exibir()
                return

        print("Filme não encontrado.")

    def alugar(self, codigo):
        for filme in self.filmes:
            if filme.codigo == codigo:
                if filme.disponivel:
                    filme.disponivel = False
                    print("Filme alugado com sucesso.")
                else:
                    print("Filme indisponível.")
                return

        print("Filme não encontrado.")

    def devolver(self, codigo):
        for filme in self.filmes:
            if filme.codigo == codigo:
                if not filme.disponivel:
                    filme.disponivel = True
                    print("Filme devolvido.")
                else:
                    print("O filme já está disponível.")
                return

        print("Filme não encontrado.")

    def remover(self, codigo):
        for filme in self.filmes:
            if filme.codigo == codigo:
                self.filmes.remove(filme)
                print("Filme removido.")
                return

        print("Filme não encontrado.")

    def estatisticas(self):
        total = len(self.filmes)
        disponiveis = 0
        alugados = 0

        if total == 0:
            print("Nenhum filme cadastrado.")
            return

        mais_antigo = self.filmes[0]
        mais_recente = self.filmes[0]

        for filme in self.filmes:
            if filme.disponivel:
                disponiveis += 1
            else:
                alugados += 1

            if filme.ano < mais_antigo.ano:
                mais_antigo = filme

            if filme.ano > mais_recente.ano:
                mais_recente = filme

        print(f"Total de filmes: {total}")
        print(f"Disponíveis: {disponiveis}")
        print(f"Alugados: {alugados}")
        print(f"Filme mais antigo: {mais_antigo.titulo} ({mais_antigo.ano})")
        print(f"Filme mais recente: {mais_recente.titulo} ({mais_recente.ano})")