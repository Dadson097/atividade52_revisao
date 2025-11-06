# Peça a quantidade q (q>0). Leia q inteiros e armazene em uma lista.
# Exiba: maior, menor, média com 2 casas, quantos pares e quantos ímpares.
# Ex.: [5, 2, 9, 2] → maior=9, menor=2, média=4.50, pares=2, ímpares=2.
# Peça a quantidade q (q>0). Leia q inteiros e armazene em uma lista.
# Exiba: maior, menor, média com 2 casas, quantos pares e quantos ímpares.
numeros = []
while True:
    numero = int(input("Digite um número ou zero para encerrar:  "))
    if numero == 0:
        break
    numeros.append(numero)
if numeros:
    pares = 0
    for numero in numeros:
        if numero % 2 == 0:
            pares += 1
    q = len(numeros)
    print(f"Maior {max(numeros)}, Menor {min(numeros)}, Média {sum(numeros)/q:.2f}, Pares {pares}, Ímpares {q-pares}")
else:
    print("Nenhum número foi digitado!")