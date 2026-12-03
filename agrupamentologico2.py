print("Sistema de notas: ")

notas=[]

nome = input ("Digite seu nome: ")

for i in range(5):
    nota = float(input(f"Digite a {i+1} ª nota: "))
    notas.append(nota)
freq = float(input("Digite a frequência do aluno:"))

media = sum(notas) / len(notas)


if media>= 7 and freq>= 75:
    resultado= "aprovado"
elif freq<75:
    resultado= "Reprovado por falta"
elif media< 5 and freq>75:
    resultado = "reprovado por nota"
else: 
   resultado = "Você está de recuperação"

print("\n--- resultado final ---")
print(f"Aluno: {nome}")
print(f"Média: {media:.2f}")
print(f"Frequência: {freq:.1f}")
print(f"Situação final: {resultado}")