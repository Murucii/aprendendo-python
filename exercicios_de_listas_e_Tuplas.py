print('🧪 Exercício 1 – Acesso por índice')

# Crie uma lista com 3 animais e mostre o primeiro e o último elemento.

animais = ['Papagaio', 'Bufalo', 'Vaca'	]

print(f'O primeiro animal é um {animais[0]} e o ultimo animal é {animais[2]}.')


print ('🧪 Exercício 2 – Manipulando uma lista')

#Dada a lista abaixo:

#    livros = ["Python", "Java", "C++"]

# Realize as seguintes ações:

#     Adicione o livro "JavaScript"

#     Remova o livro "Java"

#     Troque "Python" por "Go"

#     Mostre o tamanho da lista
   
livros = ["Python", "Java","C++"]
livros.append('JavaScript')
livros.remove('Java')
livros.insert(0, "Go")                     #tambem dava para usar o: livros[0] = "Go" que aprendi depois, ele faz os dois processos de insert + remove.
livros.remove('Python')
print(len(livros))

print ('🧪 Exercício 3 – Trabalhando com contagem e localização')

# Dada a lista abaixo:

nomes = [ "Ana", "Bruno", "Carla", "Daniel", "Eduarda", "Fernando", "Giovana", "Hugo", "Isabela", "João", "Carla", "Lucas", "Mariana", "Nuno", "Olivia", "João", "Pedro", "Carla", "Rafael", "Ana" ]

# Mostre:

#     Quantas vezes o nome Carla aparece

#     Qual o índice da primeira vez que ele aparece

print(f"O nome Carla é repetido {nomes.count('Carla')} vezes nessa lista.")
print(f"O indice da primeira vez que ele aparece é: {nomes.index("Carla")}.")


    
    

