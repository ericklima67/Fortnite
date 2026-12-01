class Celular:

    def __init__(self, marca: str, modelo: str, bateria: int):
        self.marca = marca
        self.modelo = modelo
        self.bateria = bateria

    def carregar(self, quantidade: int):
        if quantidade > 0 and self.bateria + quantidade <= 100:
            self.bateria += quantidade

    def consumir_bateria(self, quantidade: int):
        if quantidade > 0 and quantidade <= self.bateria:
            self.bateria -= quantidade

    def consultar_bateria(self):
        return self.bateria