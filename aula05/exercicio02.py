
filmes = [
    {"codigo": "01", "titulo": "Interestelar", "genero": "Ficção"},
    {"codigo": "02", "titulo": "Batman", "genero": "Ação"},
    {"codigo": "03", "titulo": "Avatar", "genero": "Fantasia"}
]

# Procurar o código
while True:
    codigo = input("Digite o código do filme: ").strip()

    filme_encontrado = None

    for filme in filmes:
        if filme["codigo"] == codigo:
            filme_encontrado = filme

    if filme_encontrado is not None:
        print("Filme encontrado!")
        print("Título atual:", filme_encontrado["titulo"])
        print("Gênero:", filme_encontrado["genero"])
        break

    print("Código não encontrado!")

# Solicitar novo título
while True:
    novo_titulo = input("Digite o novo título: ").strip()

    if novo_titulo == "":
        print("O título não pode ficar vazio!")
        continue

    repetido = False

    for filme in filmes:
        if filme != filme_encontrado:
            if filme["titulo"].lower() == novo_titulo.lower():
                repetido = True

    if repetido:
        print("Esse título já está cadastrado!")
    else:
        break

# Atualizar o título
filme_encontrado["titulo"] = novo_titulo

print("Título atualizado!")

for filme in filmes:
    print(filme)
