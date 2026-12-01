from Funcionario import Funcionario


def main():

    funcionario1 = Funcionario("Erick", "Programador", 3000.00)
    funcionario2 = Funcionario("Lucas", "Analista", 4000.00)

    funcionario1.aplicar_aumento(10)
    funcionario2.aplicar_aumento(5)

    print("=== FUNCIONÁRIO 01 ===")
    print(f"Nome: {funcionario1.nome}")
    print(f"Cargo: {funcionario1.cargo}")
    print(f"Salário: R$ {funcionario1.salario:.2f}")
    print(f"Salário anual: R$ {funcionario1.calcular_salario_anual():.2f}")

    print("\n=== FUNCIONÁRIO 02 ===")
    print(f"Nome: {funcionario2.nome}")
    print(f"Cargo: {funcionario2.cargo}")
    print(f"Salário: R$ {funcionario2.salario:.2f}")
    print(f"Salário anual: R$ {funcionario2.calcular_salario_anual():.2f}")


if __name__ == "__main__":
    main()