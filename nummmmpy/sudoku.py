import numpy as np
contador = 0 
def sudoku():
    mapa = np.full((9,9),"")
    print(mapa)
def validacao():
    coordenadas = ((0, 0),
                   (0, 3),
                   (0, 6),
                   (3, 0),
                   (3, 3),
                   (3, 6),
                   (6, 0),
                   (6, 3),
                   (6, 5)
                   )
    if x, y != ""
        return False
    
    if jogadaX <= 2:
        cod = 0
    elif jogadaX >= 3 and jogadaX <=5:
        cod = 3
    else:
        cod = 6
    if jogadaY <= 2:
        codY = 0
    elif jogadaY >= 3 and jogadaY <=5:
        codY = 3
    else:
        codY = 6
    
    cod_Final = (cod, codY)
    #boole = True
    vistos = []
    for i in range(3):
        for j in range(3): 
            if mapa[cod_Final(0) + i, cod_Final[1] + j] == valor_jogada:
                return False
          
    for c in range(len(mapa)):
        for j in range(len(mapa)):
            
def jogada():
    contador += 1
    vali = False
    while vali != True:
        jogadaX = int(input("Insira a posição da jogada no ângulo x"))
        jogadaY = int(input("Insira a posição da jogada no ângulo Y"))
        if jogadaX > -1 and jogadaY > -1 and jogadaX < 9 and jogadaY < 9:
            vali = True 
            validada = (jogadaX,jogadaY)
            print(validada)
        num = int(input("Insira um valoe entre 0, 9"))
        if num < -1 and num > 9:
            print("Jogada invalida, tente de novo")
            num = int(input("Insira um valoe entre 0, 9"))
    validacao()
