vali = False
while vali != True:
    jogadaX = int(input("Insira a posição da jogada no ângulo x: "))
    jogadaY = int(input("Insira a posição da jogada no ângulo Y: "))
    if jogadaX > -1 and jogadaY > -1 and jogadaX < 9 and jogadaY < 9:
        vali = True 
        validada = (jogadaX,jogadaY)
        print(validada)
        num = int(input("Insira um valoe entre 0, 9"))