print("1 - par ou impar")
print("2 - compare o número")
print("3 - o dobro")
op = int(input("Escolha uma opção: "))
match op:
    case 1:
        print("1 - par ou ímpar")
        num = int(input("Número: "))
        if num %2 ==0:
            print(f"{num} é par.")
        else:
            print(f"{num} é impar.")
    case 2:
        print("2 - compare o número")
        numero1 = int(input("Informe o numero 1:"))
        numero2 = int(input("Informe o numero 2:"))

        if numero1 > numero2:
            print(f"O número 1 -> {numero1} é maior do que o número 2 ->{numero2}")
        elif numero1 < numero2:
            print(f"O número 2-> {numero2} é maior do que o número 1 ->{numero1}")
        else:
            print(f"O número {numero1} é igual ao número {numero2}")
    case 3:
        print("3 - O dobro")
        valor = int(input("Informe o valor:"))
        resultado = valor*2
        print(f"O dobro de {valor} é {resultado}")