filmes = [
    {"codigo": "01", "titulo": "Interestelar"},
    {"codigo": "02", "titulo": "Batman"},
    {"codigo": "03", "titulo": "Avatar"}
]

codigo = input("Digite o código: ").strip()

for filme in filmes:
    if filme["codigo"] == codigo:

        novo_titulo = input("Novo título: ").strip()

        repetido = False

        for outro in filmes:
            if outro["titulo"].lower() == novo_titulo.lower():
                if outro != filme:
                    repetido = True

        if novo_titulo == "":
            print("Título inválido.")

        elif repetido:
            print("Título já cadastrado.")

        else:
            filme["titulo"] = novo_titulo
            print("Título atualizado!")

        break