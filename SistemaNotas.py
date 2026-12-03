#Sistema de notas escolares com menu, cadastro, edição, deleção e listar.
print("-" * 36)
print("| .: Sistema de Notas Escolares :. |")
print("-" * 36)
alunos=[]
def cadastrar():
    aluno = input("Digite o nome do aluno:")
    alunos.append(aluno.upper()) #upper força que todas as letras fiquem maiusculas
def listar():
    for i in range(len(alunos)):
        print(f"{i+1}º - {alunos[i]}")

def editar():
    if len(alunos)==0:
        print("Alunos não cadastrados")
        return
    else:
        listar()
        indice = int(input("Digite o número do aluno"))
        print("Sua escolha foi {alunos[indice-1]}")
        confirma = int(input("Deseja realmente atualizar o aluno? \n1-sim \n2-não\nDigite aqui:"))
        if confirma == 1:
            aluno = input("digite o nome do aluno: ")
            alunos[indice-1] = alunos.upper()
        else:
            print("atualização cancelada!")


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
            cadastrar()
        case 2:
            print("Iniciar Edição")
            editar()

        case 3:
            print("Deletar Cadastro")
        case 4:
            print("Listar Cadastro")
            listar()
            

    if op_menu != 9: #teste de repetição do while
        continue
    else:
        print("\nApp encerrada pelo usuário!\n")
        break

