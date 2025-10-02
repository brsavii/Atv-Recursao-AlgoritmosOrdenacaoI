# 4. Desenhar um Triângulo de Asteriscos: Implemente uma função recursiva
# que desenhe um triângulo de asteriscos com n linhas. Cada linha deve conter um
# número de asteriscos igual ao número da linha.

def desenhar_triangulo(n, linha=1):
    if linha > n:
        return
    print('*' * linha)
    desenhar_triangulo(n, linha + 1)

desenhar_triangulo(10)