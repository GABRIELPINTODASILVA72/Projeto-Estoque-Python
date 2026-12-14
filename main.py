from LetterColor import question, error, success,reset

# funtions
def cadastrarProduto():
    print(f"{success}\nproduto cadastrado\n{reset}")

def listarProduto():
    print(f"{success}\nlistar produto\n{reset}")

def registrarProduto():
    print(f"{success}\nregistrar produto\n{reset}")

def consultarEstoque():
    print(f"{success}\ncunsultar qnt do estoque\n{reset}")




opcao = 0
while opcao != 5:
    print(
    f"{question}1 - cadastrar produto{reset}\n"
    f"{question}2 - listar produtos{reset}\n" 
    f"{question}3 - registrar venda{reset}\n" 
    f"{question}4 - consultar qnt no estoque{reset}\n" 
    f"{question}5 - sair{reset}\n " 
    ) 

    opcao = int(input("digite o num correspodente: "))

    if opcao == 1:
        cadastrarProduto()

    elif opcao == 2:
        listarProduto()

    elif opcao == 3:
        registrarProduto()

    elif opcao == 4:
        consultarEstoque()

    elif opcao == 5:
        print(f"{error}\nsair\n{reset}")
        break
    else:
        print(f"{error}\nopcao nao encontrada{reset}\n")