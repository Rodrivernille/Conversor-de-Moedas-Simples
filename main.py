def conversor_moedas():
    print("=== Conversor de Moedas ===")
    print("1 - BRL para USD")
    print("2 - USD para BRL")

    taxa = 5.20  # taxa fixa de exemplo

    opc = input("Escolha: ")
    valor = float(input("Valor: "))

    if opc == "1":
        convertido = valor / taxa
        print(f"R${valor} → ${convertido:.2f} dólares")
    elif opc == "2":
        convertido = valor * taxa
        print(f"${valor} → R${convertido:.2f} reais")
    else:
        print("Opção inválida.")

conversor_moedas()
