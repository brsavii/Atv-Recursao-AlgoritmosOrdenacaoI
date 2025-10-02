import random

# Implementar em linguagem Python o pseudocódigo do algoritmo “Insertion Sort” visto na Aula.

def insertion_sort(array):
    n = len(array)
    for i in range(1, n):
        marcado = array[i]
        j = i - 1
        while j >= 0 and marcado < array[j]:
            array[j + 1] = array[j]
            j = j - 1
        array[j + 1] = marcado
    return array

# a)

lista_numeros = [random.randint(1, 10000) for _ in range(1000)]

lista_ordenada = insertion_sort(lista_numeros.copy())

print("Primeiros 10 números ordenados:", lista_ordenada[:10])
print("Últimos 10 números ordenados:", lista_ordenada[-10:])

# b)

nomes = ["Carlos", "Amanda", "Bruna", "Daniel", "Eduardo", "Fernanda", "Beatriz", "Ana"]

nomes_ordenados = insertion_sort(nomes.copy())

print("Nomes ordenados:")
print(nomes_ordenados)