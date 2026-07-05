'''
Crie um menu com 3 opções:

1. Pizza

2. Sushi

3. Salada

O usuário digita um número. O programa mostra o prato escolhido. Se digitar qualquer outro número, exiba: "Opção inválida."
'''
pedido = input('Digite um numero de 1 a 3 para definir seu pedido: 1-Pizza, 2-Sushi, 3-Salada:')
match pedido:
    case '1':
        print('Pizza')
    case '2':
        print('Sushi')
    case '3':
        print('Salada')
    case _:
        print('Opção inválida.')
        