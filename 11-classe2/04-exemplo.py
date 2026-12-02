from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Clientes:
    nome: str
    idade: str
    altura: str

ARQUIVO = 'dados_cliente.csv'
QUANTIDADE_CLIENTES = 2
lista_cliente = []

def salvar_cliente(lista_cliente):
    #salvar em um arquivo
    with open(ARQUIVO, 'a') as arquivo_clientes:
        for cliente in lista_cliente:
            arquivo_clientes.write(f'{cliente.nome}, {cliente.idade}, {cliente.altura}\n')
print('Cliente salvo com sucesso! \n')

def ler_dados_cliente():
    #lendo um arquivo
    lista_cliente.clear()
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, idade, altura = linha.strip().split(',')
            lista_cliente.append(Clientes(
                nome=nome, idade=int(idade), altura=float(altura)
            ))
    for cliente in lista_cliente:
        print(f'Nome: {cliente.nome}')
        print(f'Idade: {cliente.idade}')
        print(f'Altura: {cliente.altura}')

novo_cliente = Clientes(
    nome= input('Digite seu nome: '),
    idade= int(input('Digite sua idade: ')),
    altura= float(input('Digite sua altura: ' ))
)
lista_cliente.append(novo_cliente)
salvar_cliente(lista_cliente)
ler_dados_cliente()