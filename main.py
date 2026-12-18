CALCULADORA = str("s")

while CALCULADORA == "s":
    print("=== CALCULADORA ===")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    OPERACAO = int(input("Escolha a operação desejada: "))
    NUMERO_1 = float(input("Digite o primeiro número: "))
    NUMERO_2 = float(input("Digite o segundo número: "))

    if OPERACAO == 1:
        RESULTADO = NUMERO_1 + NUMERO_2
        print("Resultado:", RESULTADO)
    elif OPERACAO == 2:
        RESULTADO = NUMERO_1 - NUMERO_2
        print("Resultado:", RESULTADO)
    elif OPERACAO == 3:
        RESULTADO = NUMERO_1 * NUMERO_2
        print("Resultado:", RESULTADO)
    elif OPERACAO == 4:
        if NUMERO_2 == 0:
            print("Não é possível dividir por zero.")
        else:
            RESULTADO = NUMERO_1 / NUMERO_2
            print("Resultado:", RESULTADO)
    else:
        print("Operação inválida.")

    RETORNO = str(input("Deseja continuar? (s/n): "))
    if RETORNO == "s":
        CALCULADORA = "s"
    else:
        CALCULADORA = "n"
        print("Calculadora encerrada.")