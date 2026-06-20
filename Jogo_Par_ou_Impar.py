from random import randint
v = 0
while True:
    jogador = int(input('Diga um valor: '))
    computador = randint(0,10)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Par ou ímpar? [P/I]: ')).upper().strip()[0]
        if tipo not in 'PI':
            print('Opção incorreta, por favor escolha entre P ou I')

    print(f'Você jogou {jogador} e o computador {computador}, a soma deu um total de: {total}', end=' ')
    print('Deu PAR!!' if total % 2 == 0 else 'Deu ÍMPAR!!')
    
    if tipo == 'P':
        if total % 2 == 0:
            print('Você Venceu!!')
            v += 1
        else:
            print('Você Perdeu!')
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print('Você Venceu!')
            v += 1
        else:
            print('Você Perdeu!')
            break
            
    print('Vamos jogar novamente...\n')

print(f'GAME OVER!! Você venceu {v} vezes!')
