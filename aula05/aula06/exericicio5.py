
def validar_titulo(titulo):
    titulo = titulo.strip()

    if not titulo:
        return False

    return True


def mostrar_titulos(filmes):
    print("\nLista de filmes:")

    for titulo in filmes:
        print("-", titulo)


from funcoes import validar_titulo, mostrar_titulos

lista_filmes = []

nome_filme = input("Digite um filme: ")

if validar_titulo(nome_filme):
    lista_filmes.append(nome_filme)
else:
    print("Título obrigatório")

mostrar_titulos(lista_filmes)
