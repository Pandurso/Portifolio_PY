import json
import random

f = open("timeee_game/words.json", encoding="utf8")

words = json.load(f)
choice_c = random.choice(list(words.keys()))

print("Ola, seja bem vindo ao TIMEEE!!")
print("#######################################")

n_choices = 5
win = False

while n_choices > 0 and win is not True:
    print("Dica: " + words[choice_c])
    answer_user = input("Data: DDMMAAAA\n")
    print("##################################\n")

    if len(answer_user) != 8:
        print("ERRO na entrada. A resposta deve conter 8 digitos.")
        continue

    if answer_user.isdigit():
        check = []
        pontuation = 0
        for i in range(8):
            if answer_user[i] == choice_c[i]:
                check.append("✅")
                pontuation = pontuation + 1
            else:
                check.append("❌")

        print("Resposta: \n")
        print("|".join(check))
        print(" |".join(answer_user))
        print("#######################\n")   

        if pontuation == 8:
            win = True
    else:
        print("ERRO na entrada. A resposta deve ser uma data")
        continue    
    n_choices = n_choices - 1

if win == True:
    print("VITORIA!!!!")
else:
    print("DEROTA!!")
    print("A resposta era: " + choice_c)        