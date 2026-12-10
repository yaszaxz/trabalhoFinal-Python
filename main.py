import time as tm

# DECLARAÇÕES DE FUNÇÕES
def verificarEntradaNome():
    while True:
        try:
            nome = input('Digite o nome do item: ')
            if not nome:
                raise ValueError('O nome do item não pode ser vazio.')
            if nome.isdecimal():
                raise ValueError('O nome do item não pode ser composto somente de números.')
            break
        except ValueError as e:
            print(e)

    return nome

def registrarItem(itens):
    # trata espaços extras no início e no fim da string e deixa ela em caps para o programa
    # não ser case sensitive
    nomeItem = verificarEntradaNome()

    nomeItem = nomeItem.strip()
    nomeItem = nomeItem.upper()

    # percorre toda a lista de itens e compara o nome digitado com o nome armazenado
    for item in itens:
        if nomeItem == item[0]:
            # caso os valores sejam os mesmos, o programa avisa o usuário e volta para o menu principal
            print(f'"{nomeItem}" já foi cadastrado(a).')
            return

    # loop que garante que a que o limite informado seja um valor que faça sentido
    while True:
        try:
            capacidadeItem = int(input(f'Digite o máximo de {nomeItem} no inventário: '))
            if(capacidadeItem <= 0):
                # caso o valor digitado esteja fora do intervalo, o programa irá avisar e pedir
                # pro usuário digitar novamente
                raise ValueError('A capacidade máxima deve ser maior que zero.')
            break
        except ValueError:
            print('Digite apenas um número inteiro.')

    # cria o item como uma tupla
    item = (nomeItem, capacidadeItem)
    itens.append(item) # adiciona o item criado dentro da lista de itens

    print(f'"{nomeItem}" registrado com sucesso!')

    return itens

def exibirItens(itens):
    if not itens:
        print('Nenhum item foi cadastrado até o momento.')
        return

    larguraNome = 30
    larguraCapacidade = 19

    print(f'{'Nome item':<{larguraNome}} {'Capacidade máxima':>{larguraCapacidade}}')
    print(f'{'-' * larguraNome} {'-' * larguraCapacidade}')

    for nome, capacidade in itens:
        print(f'{nome:<{larguraNome}} {capacidade:>{larguraCapacidade}}')


    print('-' * (larguraNome + larguraCapacidade + 1))
    
    return

def removerItem(itens, inventario):
    if not itens:
        print('Nenhum item foi cadastrado até o momento.')
        return

    print('Os itens disponíveis estão listados abaixo:')
    exibirItens(itens)

    print(f'{'-' * (16)}MENU DE REMOÇÃO{'-' * (16)}')
    
    nomeItem = verificarEntradaNome()
    nomeItem = nomeItem.strip()
    nomeItem = nomeItem.upper()
    
    for i, (nome, capacidade) in enumerate(itens):
        if nomeItem == nome:
            print(f"{nomeItem} foi deletado com sucesso!")
            itens.pop(i)
            return itens # vai parar a função quando encontrar o item certo

    print(f'{nomeItem} não existe.')
    return

def consultarItem(itens):
    if not itens:
        print('Nenhum item foi cadastrado até o momento.')
        return

    print('Os itens disponíveis estão listados abaixo:')
    exibirItens(itens)

    nomeItem = verificarEntradaNome()
    nomeItem = nomeItem.strip()
    nomeItem = nomeItem.upper()

    for nome, capacidade in itens:
        if nomeItem == nome:
            print(f'Item: {nome}')
            print(f'Capacidade: {capacidade}')

            return

    print(f'{nomeItem} não existe.')
    return

    
# ==========================================================================================================


# DECLARAÇÕES DE VARIÁVEIS

# matriz com a seguinte estrutura:
# [[nomeItem, capacidadeItem, True]]
listaItens = [] 

# vai ser uma lista de listas
# [jogada, nome, qtdObtida]
inventario = []

jogadaAtual = 1

while(True):
    print('------------------MENU PRINCIPAL------------------')
    print('==================================================')
    print('| Registrar um item: ....................... (1) |')
    print('| Listar itens registrados ................. (2) |')
    print('| Consultar um item ........................ (3) |')
    print('| Remover um item .......................... (4) |')
    print('| Adicionar item ao inventario ............. (5) |')
    print('| Mostrar inventario ....................... (6) |')
    print('| Encerrar o programa ...................... (7) |')
    print('==================================================')

    comando = int(input('Digite um comando: '))

    # match é o equivalente ao switch do C
    match comando:
        case 1:
            print(f'{'-' * (16)}MENU DE CADASTRO{'-' * (16)}')
            print('Esse comando irá somente registrar o item na memória do programa, não ao seu inventário.')

            listaItens = registrarItem(listaItens)

            print('=' * 32)
            print('Retornando ao menu principal...')

            tm.sleep(1)
        case 2:
            print(f'{'-' * (16)}ITENS REGISTRADOS{'-' * (16)}')

            exibirItens(listaItens)
            
            retornarAoMenu = input('Aperte enter para voltar ao menu principal: ')
            print('Retornando ao menu principal...')
            tm.sleep(1)
        case 3:
            print(f'{'-' * (16)}MENU DE CONSULTA{'-' * (16)}')

            consultarItem(listaItens)

            retornarAoMenu = input('Aperte enter para voltar ao menu principal: ')
            print('Retornando ao menu principal...')
        case 4:
            listaItens = removerItem(listaItens, inventario)
            
            retornarAoMenu = input('Aperte enter para voltar ao menu principal: ')
            print('Retornando ao menu principal...')
            tm.sleep(1)
        case 7:
            print('Deseja realmente encerrar o programa? Seus dados não serão salvos.')
            confirmarSaida = input('(S/N): ')
            confirmarSaida = confirmarSaida.upper()

            if(confirmarSaida == 'S'):
                print('Encerrando programa...')
                tm.sleep(1)
                break     
        case _:
            print('Comando inválido.')
            tm.sleep(0.5)