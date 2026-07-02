class Filme:
    def __init__(self, titulo, diretor, ano, codigo):
        self.titulo = titulo
        self.diretor = diretor
        self.ano = ano
        self.codigo = codigo
        self.disponivel = True

    def exibir(self):
        print(f"Título: {self.titulo}")
        print(f"Diretor: {self.diretor}")
        print(f"Ano: {self.ano}")
        print(f"Código: {self.codigo}")

        if self.disponivel:
            print("Disponível")
        else:
            print("Indisponível")