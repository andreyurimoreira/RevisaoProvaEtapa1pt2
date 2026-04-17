from main import listar,buscar,vt,limpar


i = True

while(i):
    
    opcao = input("""
    1- Listar 
    2- buscar
    3- vizualizar tudo
    4- sair
    """)

    match opcao:
        case "1":
            listar()
        case "2":
            buscar()
        case "3":
            vt()
        case "4":
            i = False    
            limpar()
        case _: 
            print("Digite uma das opcoes disponiveis( |1|2|3|4|)")