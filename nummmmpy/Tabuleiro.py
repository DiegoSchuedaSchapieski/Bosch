import numpy as np 

def tabuleiro(n):
    desafio = np.random.randint(0,100,n*n).reshape(n,n)
    print(desafio)
    
    maxi = desafio.max()
    mini = desafio.min()
    media = desafio.mean()
    print(maxi)
    print(media)
    
    subsmin = (desafio < media)
    subsmax = (desafio > media)
    subsmed = (desafio == media)
    maximo = (desafio == maxi)
    minimo = (desafio == mini)
    


    desafio[subsmin] = -1
    desafio[subsmed] = 0
    desafio[subsmax] = 1
    desafio[maximo] = 9
    desafio[minimo] = -9
    print(desafio)
        
tabuleiro(5) 