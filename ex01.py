# 1 - Faça um programa em Python que leia um vetor de 8 posições e, em
# seguida, leia também dois valores X e Y quaisquer correspondentes a duas
# posições no vetor. Ao final, seu programa deverá escrever a soma dos
# valores encontrados nas respectivas posições, X e Y

import numpy as np

valores = np.random.randint(1, 30, 8)
print(f'Lista de valores = {valores}')

x = np.random.choice(valores)
y = np.random.choice(valores)

soma = x + y

print(f'Os valores selecionados foram {x} e {y}')
print(f'A soma dos valores {x} e {y} é igual a {soma}')