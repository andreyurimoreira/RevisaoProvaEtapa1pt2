from ler_banco import ler
import os

def  listar():
    dados = ler()
    for chave, valor in dados.items():
        print(valor)

def  buscar():
    dados = ler()
    time = input("Qual time voce quer saber? ").upper()
    for chave in dados:
        if time == chave:
            print(dados[chave])
            return
    print("Nao existe esse time")    

def vt():
    dados = ler()
    for chave, valor in dados.items():  
        print(chave, "=", valor)

def limpar():
    try:
        os.system('cls')
    except:
        os.system('clear')