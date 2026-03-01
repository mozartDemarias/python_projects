produtos = [
    {"nome": "Mouse USB", "qtd": 10, "preco": 50.00},
    {"nome": "Teclado Mecânico", "qtd": 5, "preco": 180.00},
    {"nome": "Monitor 24''", "qtd": 3, "preco": 850.00},
    {"nome": "Headset gamer", "qtd": 4, "preco": 200.00},
    {"nome": "Cabo HDMI", "qtd": 8, "preco": 35.00}
]

def encontrar_produto(nome_busca):
    for produto in produtos:
        if produto["nome"].lower() == nome_busca.lower():
            return produto
    return None

def mostrar_menu():
    print("\n=== Sistema de Gerenciamento de Estoque ===")
    print("1. Cadastrar novo produto")
    print("2. Editar produto existente")
    print("3. Remover produto")
    print("4. Buscar produto por nome")
    print("5. Exibir todos os produtos cadastrados")
    print("6. Mostrar relatório de estoque")
    print("7. Sair")
    print("===========================================")

def cadastrar_produto():
    print("\n[Cadastro de Produto]")
    nome = input("Digite o nome do produto: ")

    if encontrar_produto(nome):
        print("Erro: Produto já existe no estoque.")
        return
    try:
        qtd = int(input("Digite a quantidade em estoque: "))
        preco = float(input("Digite o preço do produto: "))
        novo_produto = {"nome": nome, "qtd": qtd, "preco": preco}
        produtos.append(novo_produto)
        print("Sucesso: Produto cadastrado!")
    except ValueError:
        print("ERRO: Quantidade e preço devem ser números.")

def editar_produto():
    print("\n[ Editar Produto ]")
    nome = input("Nome do produto a editar: ")
    produto = encontrar_produto(nome)
    if not produto:
        print(f"Produto '{nome}' não encontrado.")
        return
    try:
        produto['qtd'] = int(input(f"Nova quantidade (atual: {produto['qtd']}): "))
        produto['preco'] = float(input(f"Novo preço (atual: R$ {produto['preco']:.2f}): "))
        print("Produto atualizado com sucesso!")
    except ValueError:
        print("ERRO: Quantidade e preço devem ser números.")

def remover_produto():
    print("\n[ Remover Produto ]")
    nome = input("Nome do produto a remover: ")
    produto = encontrar_produto(nome)
    if not produto:
        print(f"Produto '{nome}' não encontrado.")
        return
    produtos.remove(produto)
    print(f"Produto '{nome}' removido com sucesso!")

def buscar_produto():
    print("\n[ Buscar produto ]")
    nome_busca = input("Digite o nome do produto: ")
    produto = encontrar_produto(nome_busca)
    if produto: 
        print(f"--- Encontrado: {produto['nome']} | Qtd: {produto['qtd']} | Preço: R$ {produto['preco']:.2f}")
    else:
        print(f"Produto '{nome_busca}' não encontrado.")

def mostrar_relatorio():
    print("\n[ Relatório de Estoque ]")
    if not produtos:
        return
    
    total_arrecadado = 0
    produto_mais_caro = produtos[0] 

    for produto in produtos:
        total_arrecadado += produto['preco'] * produto['qtd']
        if produto['preco'] > produto_mais_caro['preco']:
            produto_mais_caro = produto
    
    print(f"1. Total de itens diferentes: {len(produtos)}")
    print(f"2. Valor total em estoque: R$ {total_arrecadado:.2f}")
    print(f"3. Produto mais caro: {produto_mais_caro['nome']} (R$ {produto_mais_caro['preco']:.2f})")

def main():
    while True:
        mostrar_menu()
        escolha = input("Digite o número da opção (1-7): ").strip()

        if escolha == '1':
            cadastrar_produto()
        elif escolha == '2': 
            editar_produto()
        elif escolha == '3':
            remover_produto()
        elif escolha == '4':
            buscar_produto()
        elif escolha == '5':
            for p in produtos: print(p)
        elif escolha == '6':
            mostrar_relatorio()
        elif escolha == '7' or escolha.lower() == 'sair':
            print("Encerrando o sistema...")
            break 
        else:
            print("Opção inválida. Digite um número de 1 a 7.")

if __name__ == "__main__":
    main()