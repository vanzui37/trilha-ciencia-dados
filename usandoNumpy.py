import numpy as np  
# #todos elementos em um array devem ser do mesmo tipo, seja ele inteiro, string ou outro tipo de dado.

arr1 = np.array([1, 2, 3, 4, 5]) # Criando um array unidimensional com os números de 1 a 5.
print(arr1)

print(arr1[1],arr1[2])
print(arr1[2])
print(arr1[3])
print(arr1[4])

arr2 = np.array([[1, 2, 3], 
                 [4, 5, 6], 
                 [7, 8, 9]]) # Criando um array bidimensional (matriz) com os números de 1 a 9 organizados em 3 linhas e 3 colunas.
print(arr2)
print(arr2[0, 1]) # Acessando o elemento na primeira linha (índice 0) e segunda coluna (índice 1), que é o número 2.
print(arr2[1, 2]) # Acessando o elemento na segunda linha ( 
 # Acessando o segundo elemento do array arr1 (índice 1, que é o número 2).

print(f"Shape da matriz: {arr2.shape}") # Exibindo a forma (shape) da matriz arr2, que é (3, 3), indicando que tem 3 linhas e 3 colunas.
print(f"Número de elementos: {arr2.size}") # Exibindo o número total de elementos na matriz arr2, que é 9 (3 linhas x 3 colunas).
print(f"Tipos dos elementos: {arr2.dtype}") # Exibindo o tipo dos elementos na matriz arr2, que é int64, indicando que são números inteiros de 64 bits.

print(arr2 + 10) # Adicionando 10 a cada elemento da matriz arr2, resultando em uma nova matriz onde cada elemento é o valor original mais 10.
print(arr2 * 2) # Multiplicando cada elemento da matriz arr2 por

print(np.mean(arr2)) # Calculando a média de todos os elementos da matriz arr2, que é 5.0.
print(np.median(arr2)) # Calculando a mediana de todos os elementos da matriz arr2, que é 5.0.
print(np.std(arr2)) # Calculando o desvio padrão de todos os elementos da matriz
print(np.var(arr2)) # Calculando a variância de todos os elementos da matriz arr2

arr3 = np.array([10, 20, 30, 40, 50])
print(f"Média do array: {np.mean(arr3)}")

print(np.min(arr3)) # Encontrando o valor mínimo no array arr3, que é 10.
print(np.max(arr3)) # Encontrando o valor máximo no array arr3, que é












