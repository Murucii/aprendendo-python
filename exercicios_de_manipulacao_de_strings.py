#EXERCICIOS DE MANIPULAÇÃO DE STRINGS

print('Exercício 1 – Primeira e Última Letra')
'''
Peça ao usuário para digitar uma palavra. Mostre:

    A primeira letra

    A última letra
'''
print('=====================================================')

palavra = input('digite uma palavra:')
print(palavra[0:1])
print(palavra[-1])

print('=====================================================')
print('Exercício 2  Pegando um trecho da frase')
'''
Peça ao usuário uma frase e dois números: início e fim. Mostre o fatiamento da frase entre esses índices.
'''
frase = input('Me de uma frase:')
num1 = int(input("digite um numero: "))
num2 = int(input("digite outro numero: "))
 
print(f"A frase fatiada é: {frase[num1:num2]}")


print('Exercício 3  Detectando palavras proibidas')
'''
Peça ao usuário para escrever uma mensagem. Verifique se ela contém a palavra "bomba", e imprima um alerta se sim.
'''
mensagem = input("Escreva uma mensagem:")
if mensagem == "bomba":
     print("ALERTA DE BOMBA!")
else:
    print("tudo tranquilo.")
  

print("Exercício 4  Arrumando o texto")
'''
Dada uma variável frase = "    @prendendo @ progr@m@r   "  com espaços nas pontas e letras bagunçadas, o programa deve:

    Remover espaços do início/fim (usando o .strip())

    Trocar todas as letras "@" por "a" (usando o .replace())

    Colocar a primeira letra de cada palavra em maiúsculo (usando o .Title())
'''
frase = "    @prendendo @ progr@m@r    "

#Remover espaços do início/fim

frase = frase.strip()


#Trocar todas as letras "@" por "a"

frase = frase.replace('@','a')

#Colocar a primeira letra de cada palavra em maiúsculo

frase = frase.title()

print (frase)



