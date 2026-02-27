#importação da biblioteca
import random 
#sorteio de número aleatório
numero = random.randint(0,10)
#teste
print(numero)
tentativas = 1
while (tentativas <= 3):
    print("tentativa:", tentativas)
    chute = int(input("Digiteo seu chute(0 a 10):"))
    if chute == numero:
        print("vc e foda")
        break
    else:
        print("errou :c")
    tentativas = tentativas + 1
    print("### FIM DE JOGO###")
    