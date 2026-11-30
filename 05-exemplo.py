from dataclasses import dataclass
import os
os.system('cls')

ARQUIVO = 'gestao_clientes.csv'

@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str

# FUNÇÃO PARA ACESSAR OS DADOS DE TODOS OS CLIENTES NO ARQUIVO GESTÃO CLIENTES.CSV.
def salvar_clientes():
    print('\n== CADASTRAR CLIENTE ==')
    cadastrar = Cliente(
        nome=input('Digite seu nome: '),
        telefone=input('Digite seu telefone: '),
        email=input('Digite seu e-mail: ')
    )
    with open(ARQUIVO, 'a') as arquivo_clientes:
        arquivo_clientes.write(f'{cadastrar.nome},{cadastrar.telefone},{cadastrar.email}\n')
    print('Cliente cadastrado com sucesso! ')

def mostrar_dados_clientes():
        print('== TODOS OS CLIENTES ==')
        lista_clientes = []
        with open(ARQUIVO, 'r') as arquivo_clientes:
            for linha in arquivo_clientes:
                nome, telefone, email = linha.strip().slip(',')
                lista_clientes.append(Cliente(nome,email, telefone))
        for cliente in lista_clientes:
            print(f'Nome: {cliente.nome}')
            print(f'Nome: {cliente.telefone}')
            print(f'Nome: {cliente.email}')
            print('='*15)
def excluir_cliente():
    print('\n== EXCLUIR CLIENTE ==')
    nome_excluir = input('Digite o nome do cliente que deseja excluir: ')
    lista_clientes = []
    while True:
        print('''
=== GESTÃO DE CLIENTES ===
1- CADASTRAR CLIENTE
2-EXIBIR TODOS OS CLIENTES
3- SAIR
''')
        opcao = input('\nESCOLHA: ')
        match opcao:
            case 1:
                salvar_clientes()
            case 2:
                mostrar_dados_clientes()
            case 3:
                exit()
            case _:
                print('\nOpção inválida! Tente novamente..')
        input('\nPressione enter para continuar...')
        os.system('cls')