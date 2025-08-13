while True:
    print ("""====calculadora====
    [1]soma
    [2]subtração
    [3]multiplicação
    [4]divisão
    [5]sair
    =====================""")
    operacao = int(input("Selecione o número da operação desejada"))
    if operacao == 5:
     print("saindo")
     break
    n1 = int(input("Digite o primeiro número"))
    n2 = int(input("Digite o segundo número"))
    if operacao == 1:
        resultado = n1 + n2
        print (f"o resultado da soma é: {resultado}")
    elif operacao == 2:
        resultado = n1 - n2
        print (f"o resultado da subtração é: {resultado}")
    elif operacao == 3:
        resultado = n1 * n2
        print (f"o resultado da multiplicação é: {resultado}")
    elif operacao == 4:
        resultado = n1 / n2
        print (f"o resultado da divisão é: {resultado}")
    else:
            print("Operação inválida")