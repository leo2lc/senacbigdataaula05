# if, elif e else
# nota = float(input('Digite a nota: '))
# media = 8

# if nota >= media:
#     print(f'aluno aprovado, nota: {nota}')
# elif nota >= 5:
#     print(f'aluno em recuperação: {nota}')
# else:
#     print(f'aluno reprovado, nota: {nota}')

#_____________________________________________________

num = float(input('Digite um número: '))

match num:
    case num if num > 1:
        print(f'{num} é positivo')
    case num if num < -1:
        print(f'{num} é negativo')
    case _:
        print(f'{num} é neutro')
    