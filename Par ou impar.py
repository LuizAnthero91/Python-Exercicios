número = int(input('Digite um numero:'))
resultado = número %2
if resultado ==0:
    print('O Numero {} é PAR'.format(número))
else:
    print('O numero {} é Ímpar'.format(número))
