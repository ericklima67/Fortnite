class Livro:
    def __init__(
        self,
        titulo: str,
        autor: str,
        paginas: int,
        ano_publicacao: int,
        disponibilidade: bool = True
    ):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.ano_publicacao = ano_publicacao
        self.disponibilidade = disponibilidade


def main():
    livro1 = Livro("Dom Casmurro", "Machado de Assis", 256, 1899)
    livro2 = Livro("O Hobbit", "J.R.R. Tolkien", 310, 1937)

    livro1.disponibilidade = False

    print("LIVRO 1")
    print(livro1.titulo)
    print(livro1.disponibilidade)

    print("----------------")

    print("LIVRO 2")
    print(livro2.titulo)
    print(livro2.disponibilidade)


if __name__ == "__main__":
    main()