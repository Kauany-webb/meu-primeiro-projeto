distancia = float(input('Qual a distancia da sua viagem? '))
print('Você esta prestes a começar uma viagem de {} km.'.format(distancia))

if distancia <=200:
   preço = distancia * 0.50
else:
   preço = distancia * 0.45
   print('E o preço da sua passagem sera de R${:.2f}'.format(preço))

a = int(input('Primeiro valor: '))
b = int(input('Segundo valor: '))
c = int(input('Terceiro valor: '))
menor = a 
if b < a and b < c:
   menor = b 
if c < a and c < b:
   menor = c 
print('O numero menor é {}.'.format(menor))

import random
n1 = str(input('Primeiro aluno: '))
n2 = str(input('Segundo aluno: '))
n3 = str(input('Terceiro aluno: '))
n4 = str(input('Quarto aluno: '))
lista = [n1, n2, n3, n4]
escolhido = random.choice(lista)
print('O aluno escolhido foi {}'.format(escolhido))
##############################

nome = str(input('Digite seu nome completo: ')).strip()
print('Analisando seu nome...')
print('Seu nome em maiusculas é {}'.format(nome.upper()))
print('Seu nome em minusculas é {}'.format(nome.lower()))
print('Seu nome ao todo tem {} letras'.format(nome.len()))

