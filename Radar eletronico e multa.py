velocidade = float(input('digite a velocidade:'))
if velocidade > 80:
    print('Voce foi multado')
    multa = (velocidade-80)*7
    print('Voce foi multado em R${:.2f}'.format(multa))
print('Tenha um bom dia, dirija com segurança!')

