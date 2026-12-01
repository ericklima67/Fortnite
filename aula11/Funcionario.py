class Funcionario:

    def __init__(self, nome: str, cargo: str, salario: float):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def aplicar_aumento(self, percentual: float):
        if percentual > 0:
            self.salario += self.salario * (percentual / 100)

    def calcular_salario_anual(self):
        return self.salario * 12