import sys

cpf_str= input('Digite seu CPF: ')
remover= '.-'
cpf= ''

if cpf_str == cpf_str[0] * len(cpf_str):
    print('Você enviou dados repetidos')
    sys.exit()

for d in cpf_str:
    if d not in remover:
        cpf += d
cpf_teste_1= cpf[:-2]

lista = []
indice= 10
for digito in cpf_teste_1:
    digito_int= int(digito)
    multiplicacao= digito_int * indice
    lista.append(multiplicacao)
    indice -= 1

soma= 0
for i in lista:
    soma += i

nova_soma = soma * 10
resto = nova_soma % 11

if resto > 9:
    primeiro_digito = 0
else:
    primeiro_digito = resto


cpf_teste_2= cpf[:-1]

resultado = 0
contador = 11

for digito in cpf_teste_2:
    resultado += int(digito) * contador
    contador -= 1

novo_resultado = (resultado * 10) % 11
if novo_resultado > 9:
    novo_resultado = 0
else:
    novo_resultado = novo_resultado

cpf_gerado= cpf_teste_1 + str(primeiro_digito) + str(novo_resultado)

if cpf == cpf_gerado:
    print('Seu CPF é válido')
else:
    print('Esse CPF não é válido')