while True:
    numero = int(input("quantas verificações fazer?"))
    if numero % 2 == 0: 
        print("o numero é par:")
    else:
        print("o numero é ímpa")
        opcao = input("deseja continuar? (s/n): ")
        if opcao.lower() != 's' :
            print("programa encerrado")
            break
