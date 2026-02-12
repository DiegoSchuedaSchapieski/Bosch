import numpy as np
def caminhos(n):
    caminhos = ((1,0),
                (0,1),
                (-1,0),
                (0,-1))
    matrix = np.random.randint(0,20,n*n).reshape((n,n))
    resultado = np.full((n,n),0)
        
    for i in range(n*n):
        linha = i // n
        coluna = i % n
        
        for c in caminhos:
            maior = True
            if(linha + c[0] < 0) or (linha + c[0] >= n) or (coluna + c[1] < 0) or ( coluna + c[1] >= n):
                continue
            elif(matrix[linha,coluna] <= matrix [linha + c[0], coluna + c[1]]):
                maior = False
                break
        
        if maior:
            resultado[linha, coluna] = 1 
    return (f"{matrix}\n{resultado}")
print(caminhos(4))