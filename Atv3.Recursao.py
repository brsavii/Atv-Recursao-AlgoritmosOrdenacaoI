# 3. Verificar Palíndromo: Desenvolva uma função recursiva que verifique se uma
# palavra é um palíndromo (se a palavra lida de trás para frente é a mesma)

def eh_palindromo(palavra):
    if len(palavra) <= 1:
        return "é palíndromo"
    elif palavra[0] != palavra[-1]:
        return "não é palíndromo"
    else:
        return eh_palindromo(palavra[1:-1])
    
print(eh_palindromo("radar"))
print(eh_palindromo("python"))
