print('Seja muito bem vindo ao quiz do Matheus')
answer_user = input('Quer começar? (S/N) ')
if answer_user != 'S': 
    quit()
print('Começando...')
print('Quem desenvolveu o jogo GTA? \n (A) Rockstar Games \n (B) Ubisoft \n (C) Activision \n (D) EA \n')
answer_1 = input('Resposta: ')
if answer_1 == 'A':
    print('Correct!')
else: 
    print('Incorrect!')