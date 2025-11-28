# Area de acesso
# codigo = int(input('Digite o código: '))
# match codigo:
#     case 1:
#         print('Acesso Academia')
#     case 2:
#         print('Piscina')
#     case 3:
#         print('Vip')
#     case 4 | 5:
#         print('Estacionamento')
#     case 6 | 7 | 8:
#         print('Área Comum')
#     case 9:
#         print('Área Técnica')
#     case _:
#         print('Opção Inválida')

# Area de acesso com 'if' em intervalos

# codigo = int(input('Digite o código: '))
# match codigo:
#     case 1:
#         print('Acesso Academia')
#     case 2:
#         print('Piscina')
#     case 3:
#         print('Vip')
#     case num if num == 4 or num == 5:
#         print('Estacionamento')
#     case num if 6 <= num <= 8:
#         print('Área Comum')
#     case 9:
#         print('Área Técnica')
#     case _:
#         print('Opção Inválida')

#___________________________________________________________
# Verificar Maioridade
        
idade = int(input('Idade: '))

match idade:
    case i if i < 12:
        print('Quianço')
    case i if 12 <= i < 18:
        print('Aborrecente')
    case i if i >= 18:
        print('Adultero')
    case _:
        print('Valor Inválido')