class Carro:
    def __init__(
        self,
        marca: str = "Bugatti",
        velocidade: float = 67,
        peso: float = 2043,
        cor: str = "rosa",
        ano: int = 2016,
    ):
        self.marca = marca
        self.velocidade = velocidade
        self.peso = peso
        self.cor = cor
        self.ano = ano


    def acelerar (self) -> None:
        print(f"\nO carro {self.marca} acelerou pois estava dando fuga!")

    def frear (self) -> None:
        print(f"\nO carro {self.marca} que estava a {self.velocidade}km/h freiou se não ele iria atropelar Civis!")
    
    def buzinar (self) -> None:
        print(f"\nO carro {self.marca} buzinou porque estava no transito.")

    def mostrar_informacoes(self) -> None:
        print("\n===== INFORMAÇÕES DO CARRO =====")
        print(f"Marca:       {self.marca}")
        print(f"Velocidade:  {self.velocidade} km/h")
        print(f"Peso:        {self.peso} kg")
        print(f"Cor:         {self.cor}")
        print(f"Ano:         {self.ano}")
        print("================================")