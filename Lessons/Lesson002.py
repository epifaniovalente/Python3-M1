# ======== OPERADORES ARITMETICOS =========

preced1 = 5 + 3 * 2
print(preced1)

preced2 = 3*5 + 4**2
print(preced2)

preced3 = 3* (5+4)**2
print(preced3)

# print(365**400)

# Potencia usando a função interna
print(pow(4,3))

valor = int(input('digite um valor: '))
valor2 = int(input('Digite outro valor: '))

soma = valor + valor2
mult = valor * valor2
div = valor / valor2
divInt = valor // valor2
expon = valor ** valor2

print('A soma é {}, o produto é {}, \n a divisão é {:.2f}'.format(soma,mult,div), end='»»')
print('A divisão inteira é {}, e potencia é {}'.format(divInt, expon))