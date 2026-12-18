calculadora = str("s")

while calculadora == "s":
    print("=== CALCULADORA ===")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    operacao = int(input("Escolha a operação desejada: "))
    numero_1 = float(input("Digite o primeiro número: "))
    numero_2 = float(input("Digite o segundo número: "))

    if operacao == 1:
        resultado = numero_1 + numero_2
        print("Resultado:", resultado)
    elif operacao == 2:
        resultado = numero_1 - numero_2
        print("Resultado:", resultado)
    elif operacao == 3:
        resultado = numero_1 * numero_2
        print("Resultado:", resultado)
    elif operacao == 4:
        if numero_2 == 0:
            print("Não é possível dividir por zero.")
        else:
            resultado = numero_1 / numero_2
            print("Resultado:", resultado)
    else:
        print("Operação inválida.")

    retorno = str(input("Deseja continuar? (s/n): "))
    if retorno == "s":
        calculadora = "s"
    else:
        calculadora = "n"
        print("Calculadora encerrada.")