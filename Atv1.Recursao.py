# 1. Contagem de Dígitos em um Número: Crie uma função recursiva que receba
# um número inteiro positivo e retorne o número de dígitos desse número.

def contar_digitos(n):
    if n < 10:
        return 1
    else:
        return 1 + contar_digitos(n // 10)
    
    
print(contar_digitos(7)) 