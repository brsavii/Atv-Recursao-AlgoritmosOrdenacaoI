# 2. Somar Elementos de uma lista: Escreva uma função recursiva que receba
# uma lista de números inteiros e retorne a soma de todos os seus elementos.

def soma_lista(lista):
    if not lista:
        return 0
    else:
        return lista[0] + soma_lista(lista[1:])
    
print(soma_lista([2, 1, 1, 1, 1]))
