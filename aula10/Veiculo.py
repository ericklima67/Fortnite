class Veiculos:
    def __init__(
        self,
        marca: str = "Ferrari",
        modelo: str = "488 GTB",
        ano: int = 2026,
        cor: str = "Rosa",
        preco: float = 2000000.00,
    ):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        self.preco =preco 

    def ligar(self):
        print (f"A {self.marca} do {self.modelo} foi ligada")

    def desligar(self):
        print (f"A {self.marca} do {self.modelo} foi desligada")
    
    def aplicar_desconto (self, desconto):
        self.preco -= desconto
        print(f"Com o valor fica {self.preco}")