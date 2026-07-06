'''
Peça para o usuário digitar um meio de transporte.
Mostre uma mensagem conforme a entrada:
"carro" → "Veículo terrestre"
"bicicleta" → "Transporte sustentável"
"avião" ou "helicóptero" → "Transporte aéreo"
Qualquer outro → "Transporte desconhecido"
'''
meio_de_transporte = input('digite um meio de transporte:')
match meio_de_transporte:
    case 'carro':
        print('veiculo terrestre')
    case 'bicicleta':
        print('transporte sustentavel')
    case 'avião' | 'helicóptero':
        print('Transporte aéreo')
    case _:
        print('Transporte Desconhecido')
        
        