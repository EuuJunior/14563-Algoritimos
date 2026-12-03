#Sistema de notas escolares com menu, cadastro, edição, deleção e listar.
print("-" * 36)
print("| .: Sistema de Notas Escolares :. |")
print("-" * 36)
alunos=[]
alunos.append("THOR")
alunos.append("HULK")
alunos.append("WOLVERINE")

def cadastrar():
    aluno = input("Digite o nome do aluno:")
    alunos.append(aluno.upper()) #upper força que todas as letras fiquem maiusculas
def listar():
    if len(alunos)==0:
        print("Alunos não cadastrados")
        return
    else:
        for i in range(len(alunos)):
            print(f"{i+1}º - {alunos[i]}")




def ordenar():
    if len(alunos)==0:
        print("Alunos não cadastrados")
        return
    else:
        alunosOrder = alunos.copy()
        alunosOrder.sort() #ordena valores do vetor
        for i in range(len(alunosOrder)):
            print(f"{i+1}º - {alunosOrder[i]}")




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
            alunos[indice-1] = aluno.upper()
            
        else:
            print("atualização cancelada!")

def deletar():
    if len(alunos)==0:
        print("Alunos não cadastrados")
        return
    else:
        listar()
        indice = int(input("Digite o número do aluno que você quer remover:"))
        print("Sua escolha foi {alunos[indice-1]}")
        confirma = int(input("Deseja realmente remover o aluno? \n1-sim \n2-não\nDigite aqui:"))
        if confirma == 1:
            alunos.remove(alunos[indice-1])
        else:
            print("Remover cancelado!")
        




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
            deletar()
        case 4:
            print("Listar Cadastro")
            opLista = int(input("1 para listar \n2 para listar ordernado crescente\nDigite aqui: "))
            if opLista == 1:
                listar()
            elif opLista == 2:
                ordenar()
            else:
                print("Opção inválida!")
            

    if op_menu != 9: #teste de repetição do while
        continue
    else:
        print("\nApp encerrada pelo usuário!\n")
        break

