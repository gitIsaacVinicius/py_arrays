# 2 - Leia um vetor de 10 posições. Contar e escrever quantos valores pares
# ele possui.

import numpy as np

numeros = np.random.randint(1, 20, 10)
print(f'Lista de números = {numeros}')

num_par = 0

for numero in numeros:
    if numero % 2 == 0:
        num_par += 1

print(f'Há {num_par} números pares na lista')