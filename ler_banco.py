import json 

def ler():
    with open('times.json', 'r', encoding='utf-8') as arquivo:
        dado = json.load(arquivo)
    return(dado)

