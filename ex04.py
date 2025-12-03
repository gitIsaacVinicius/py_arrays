# 4 - Gere um array bidimensional 4x4 com valores inteiros aleatórios entre 10 e 100 e 
# imprima o maior valor, o menor e a soma de toda a matriz.

import numpy as np

# Array 4x4 com inteiros aleatórios entre 10 e 100
matriz = np.random.randint(10, 101, (4, 4))

print(f"Matriz 4x4:\n{matriz}")

maior_valor = np.max(matriz)
menor_valor = np.min(matriz)
soma_total = np.sum(matriz)

print(f"\nO maior valor da matriz é: {maior_valor}")
print(f"O menor valor da matriz é: {menor_valor}")
print(f"A soma de todos os valores é: {soma_total}")