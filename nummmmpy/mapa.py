import numpy as np

desafio = np.random.randint(0,101, 20).reshape(5,4)
print(desafio)
menor = (desafio < 30)
entre = ((desafio >= 30) & (desafio <= 70))
maior = (desafio > 70)

desafio[menor] = 0 
desafio[entre] = 1
desafio[maior] = 2

print(desafio)