class Pet:
    def init (
        self,
        nome: str = None,
        especie: str = None,
        idade: int = 0,
        peso: float = 0.0,
        vacinado: bool = False,
    ):
        self.nome = nome
        self.especie = especie
        self.idade = idade
        self.peso = peso
        self.vacinado = vacinado