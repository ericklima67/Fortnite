class Veiculo:

    def __init__(self, marca: str, modelo: str):
        self.marca = marca
        self.modelo = modelo
        self.velocidade_atual = 0

    def acelerar(self, valor: int):
        if valor > 0:
            self.velocidade_atual += valor

    def frear(self, valor: int):
        if valor > 0 and valor <= self.velocidade_atual:
            self.velocidade_atual -= valor

    def consultar_velocidade(self):
        return self.velocidade_atual