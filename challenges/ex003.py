# UM PROGRAMA QUE LEIA ALGO PELO TECLADO E MOSTRA NA TELA O SEU TIPO PRIMITIVO E TODAS AS INFORMAÇÕES POSSIVEIS SOBRE ELA.


varivael = input('digite alguma informação: ')

print('O seu tipo primitivo é: ',type(varivael))
print('a informação é alfabetico?',varivael.isalpha())
print('a informação está em minuscula?s',varivael.islower())
print('a informação so tem espaçamento?',varivael.isspace())