
filme = {
    "titulo": "Toy story",
    "duracao": 81
}

novo_titulo = "Toy story atualizado"
nova_duracao = 0

if nova_duracao <= 0:
    print("Atualização recusada.")
else:
    filme["titulo"] = novo_titulo
    filme["duracao"] = nova_duracao

print(filme)