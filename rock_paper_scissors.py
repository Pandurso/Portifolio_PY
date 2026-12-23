import random

user_points = 0
computer_points = 0

options = ["r", "s", "p"]


while True:
    user_choice = input("Escolha R(Rock)/S(Scissors)/P(Paper) ou Q para sair.").lower()

    if user_choice == 'q':
        break

    if user_choice not in options:
         continue

    computer_choice = random.randint(0, 2)
    # 0 : R, 1 : S, 2 : P
    computer_option = options[computer_choice]

    print("O computador escolheu" + computer_option)

    if user_choice == computer_option:
        print("Empate!")

    elif user_choice == "r" and computer_option == "s":
        print("Você ganhou!")
        user_points = user_points + 1

    elif user_choice == "s" and computer_option == "p":
            print("Você ganhou!")
            user_points = user_points + 1

    elif user_choice == "p" and computer_option == "r":
            print("Você ganhou!")
            user_points = user_points + 1

    else:
         print("Você perdeu!")
         computer_points = computer_points + 1
    
print("Sua pontuação: " + str(user_points))
print("Pontuaçao do computador: " + str(computer_points))

if computer_points > user_points:
    print("DERROTA!!")
elif computer_points == user_points:
    print("EMPATE")
else:
    print("VITORIA!!")
