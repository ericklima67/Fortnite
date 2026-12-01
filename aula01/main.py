from Carro import Carro


def main() -> None:
    carro1 = Carro()

    carro1.mostrar_informacoes()

    print("\n===== AÇÕES DO VEÍCULO =====")

    carro1.acelerar()
    carro1.frear()
    carro1.buzinar()


if __name__ == "__main__":
    main()