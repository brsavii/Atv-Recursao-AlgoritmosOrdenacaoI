import random
# Implementar em linguagem Python o pseudocódigo do algoritmo “Bubble Sort” visto na Aula.

# a)
def bubble_sort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:

                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp
    return array

lista_numeros = [random.randint(1, 10000) for _ in range(1000)]

lista_ordenada = bubble_sort(lista_numeros.copy())

print("Primeiros 10 números ordenados:", lista_ordenada[:10])
print("Últimos 10 números ordenados:", lista_ordenada[-10:])

# b)
nomes = ["Carlos", "Amanda", "Bruna", "Daniel", "Eduardo", "Fernanda", "Beatriz", "Ana"]

nomes_ordenados = bubble_sort(nomes.copy())

print("Nomes ordenados:")
print(nomes_ordenados)