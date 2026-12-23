print("Seja muito bem vindo ao quiz de GTA")

answer_user = input("Quer começar? (S/N)")

print (answer_user)

if answer_user != "S":
    quit()

score = 0

print ("Começando...")
print ("Quem desenvolveu o jogo Grand Theft Auto (GTA)? \n (A) Rockstar Games \n (B) Ubisoft \n (C) Actvision \n (D) EA \n")
answer_1 = input ("Resposta: ")

if answer_1 == "A":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Qual o nome do protagonista do GTA San Andreas? \n (A) Carlos jonh \n (B) Carl Jaqueline \n (C) Carl Jonhson \n (D) Carlos jonhson \n ")
answer_2 = input ("Resposta: ")

if answer_2 == "C":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Em qual cidade fictícia se passa a maior parte da história de GTA: San Andreas (e também de GTA V)? \n (A) Vice city \n (B) Liberty City \n (C) Los Santos \n (D) Las Aventuras \n")
answer_3 = input ("Resposta: ")

if answer_3 == "C":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Em GTA V, quais são os três protagonistas jogáveis?? \n (A) Tommy, Claude e CJ \n (B) Michael, Franklin e trevor \n (C) Niko, Johnny e Luis \n (D) Michael, Lamar e Lester \n")
answer_4 = input ("Resposta: ")

if answer_4 == "B":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Qual jogo da franquia introduziu pela primeira vez a mecânica de trocar entre três personagens durante as missões? \n (A) GTA IV \n (B) GTA: Vice City \n (C) GTA V \n (D) GTA: San Andreas \n")
answer_5 = input ("Resposta: ")

if answer_5 == "C":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Qual é o nome da organização secreta (paródia do FBI) no universo de GTA? \n (A) LSPD \n (B) Merryweather \n (C) NOOSE \n (D) FIB \n")
answer_6 = input ("Resposta: ")

if answer_6 == "D":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Qual é o nome do protagonista de GTA: Vice City? \n (A) Claude \n (B) Tommy Vercetti \n (C) Tony Cipriani \n (D) Victor Vance \n")
answer_7 = input ("Resposta: ")

if answer_7 == "B":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Em GTA: San Andreas, qual é o nome da gangue liderada por CJ e Sweet? \n (A) Ballas \n (B) Los Santos Vagos \n (C) Grove Street Families \n (D) Varrios Los Aztecas \n")
answer_8 = input ("Resposta: ")

if answer_8 == "C":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Em GTA V, qual é o nome do cachorro da raça Rottweiler que pertence a Lamar, mas frequentemente acompanha Franklin? \n (A) Chop \n (B) Rex \n (C) Spike \n (D) Buster \n")
answer_9 = input ("Resposta: ")

if answer_9 == "A":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print ("Em GTA V, qual é o nome do hacker que planeja os grandes assaltos junto com Michael, Franklin e Trevor? \n (A) Lester Crest \n (B) Lamar Davis \n (C) Devin Weston \n (D) Ron Jakowski \n")
answer_10 = input ("Resposta: ")

if answer_10 == "A":
    print ("Correto!")
    score = score + 1
else:
    print ("Incorreto!")

print (f"Quiz acabou... \n Pontuaçao: {score}/10")

