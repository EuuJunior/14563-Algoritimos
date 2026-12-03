#criar menu de sistema que só encerra a app quando o usuário escolher
print("-" * 25)
print("| .: Menu de Sistema :. |")
print("-" * 25)


while (True): # Faz primeiro e testa depois
    print("1 - Cadastrar")  
    print("2 - Editar")  
    print("3 - Deletar")  
    print("4 - Exibir")  
    print("9 - Sair")  
    try:
        op_menu = int(input("Digite a opção desejada: "))
    except ValueError:
        print("Erro: opção inválida! Tente novamente!")
    continue

    if op_menu > 4 and op_menu < 9 or op_menu > 9 or op_menu < 1:
        print("Erro: opção de menu inválida! Tente novamente!") 

    match op_menu:
        case 1:
            print("Iniciar Cadastro")
        case 2:
            print("Iniciar Edição")
        case 3:
            print("Deletar Cadastro")
        case 4:
            print("Listar Cadastro")

    if op_menu != 9: #teste de repetição do while
        continue
    else:
        print("\nApp encerrada pelo usuário!\n")
        break
  