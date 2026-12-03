print("Controle de Estoque:")

produto = input("Digite o nome do seu produto:")
qntProdutos = int(input("Informe a quantidade de estoque:"))
venda=[]

for i in range(4):
    vendas = int(input(f"Digite suas {i+1} vendas:"))
    venda.append(vendas)

media = sum(venda) / len(venda)

if media <= qntProdutos:
    resultado = "O estoque está adequado"
elif media > qntProdutos and qntProdutos > 0:
    resultado="Seu estoque está abaxio do normal"
else:
    resultado="Seu estoque está esgotado"

print("\n---Relatório de Estoque ---")
print(f"Nome do seu produto:{produto}")
print(f"Média: {media:.2f}")
print(f"Estoque atualmente: {qntProdutos}%")
print(f"Situação do estoque: {resultado}")

