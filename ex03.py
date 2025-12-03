# 3 - Fazer um programa em Python para ler 5 valores e, em seguida, mostrar
# a posição onde se encontram o maior e o menor valor.

import numpy as np

valores = []

maior_valor = 0
menor_valor = 0
posicao_maior = 0
posicao_menor = 0

# Loop para gerar 5 valores aleatórios e preencher a lista
for i in range(5):
    # Gera um número aleatório entre 1 e 100
    numero_aleatorio = np.random.randint(1, 20)
    valores.append(numero_aleatorio)
    
    # Se for o primeiro número, ele é o maior e o menor
    if i == 0:
        maior_valor = numero_aleatorio
        menor_valor = numero_aleatorio
        posicao_maior = i
        posicao_menor = i
    else:
        # Verifica se o número atual é maior que o maior já encontrado
        if numero_aleatorio > maior_valor:
            maior_valor = numero_aleatorio
            posicao_maior = i
        
        # Verifica se o número atual é menor que o menor já encontrado
        if numero_aleatorio < menor_valor:
            menor_valor = numero_aleatorio
            posicao_menor = i

# Exibe o array completo para referência
print(f"Lista de valores aleatórios: {valores}")

# Exibe o resultado final
print(f"\nO maior valor é {maior_valor} e está na posição {posicao_maior}.")
print(f"O menor valor é {menor_valor} e está na posição {posicao_menor}.")