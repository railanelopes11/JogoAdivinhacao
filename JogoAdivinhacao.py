from random import randint
from time import sleep 

computador = randint (0,10)
print ("-."*30)
print (" Vou pensar em número de  a 10. Tente acertar!")
print ("-."*30)
jogador = int(input("Em que número eu pensei: "))
print ("Processando...")
sleep(3)

if computador == jogador:
    print (f"Parabéns! Você acertou." )
else:
    print (f"Você errou, O número escolhido era {computador}.")



