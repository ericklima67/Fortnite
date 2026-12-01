class Celular:
    def __init__(
        self,
        marca: str = "Samsung",
        modelo: str = "Galaxy S24",
        armazenamento: int = 256,
        bateria: int = 5000,
        ligado: bool = False
    ):
        self.marca = marca
        self.modelo = modelo
        self.armazenamento = armazenamento
        self.bateria = bateria
        self.ligado = ligado

    def exibir_informacoes(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Armazenamento: {self.armazenamento} GB")
        print(f"Bateria: {self.bateria} mAh")
        print(f"Ligado: {self.ligado}")
        print("------------------------")


def main():
    # Argumentos posicionais
    celular1 = Celular("Apple", "iPhone 16", 128, 3500, True)

    # Argumentos nomeados
    celular2 = Celular(
        marca="Motorola",
        modelo="Edge 50",
        armazenamento=256,
        bateria=5000,
        ligado=True
    )

    # Valores padrão
    celular3 = Celular()

    celular1.exibir_informacoes()
    celular2.exibir_informacoes()
    celular3.exibir_informacoes()


if __name__ == "__main__":
    main()