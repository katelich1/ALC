import numpy as np
##guia1-labo
##precondicion: recibo siempre un A que ya es np.array
##ej1
def esCuadrada(A):
    f,c=A.shape
    return f==c

##ej2 
def triangSup(A):
    f,c=A.shape
    i=0
    B=A.copy()
    while i<f:
        for j in range(0,i+1,1):
            B[i,j]=0
        i+=1
    return B
##ej3
def triangInf(A):
    B=A.copy()
    f, c = A.shape
    i=0
    while i<f:
        for j in range(i, c, 1):
            B[i,j]=0
        i+=1
    return B
##ej4
def diagonal(A):
    f,c=A.shape
    i=0
    B=A.copy()
    while i<f:
        for j in range(0,c,1):
            if i!=j:
                B[i,j]=0
        i+=1
    return B
##ej5
def traza(A):
    resp = np.inf
    f,c=A.shape
    if esCuadrada(A):
        resp=0
        i=0
        while i<f:
            resp+=A[i,i]
            i+=1
    return resp
##ej6
def traspuesta(A):
    f,c=A.shape
    B=np.zeros((c,f))
    i=0
    while i<c:
        for j in range(0,f,1):
            B[i,j]=A[j,i]
        i+=1
    return B
##ej7
def esSimetrica(A):
    if esCuadrada(A):
        B=traspuesta(A)
        f,c=A.shape
        i=0
        while i<f:
            for j in range(0,c,1):
                if A[i,j]!=B[i,j]:
                    return False
            i+=1
        return True
    else: 
        return False
##ej8
def calcularAx(A,x):
    B=A.copy()
    
    return B
#Definición de matriz

x=np.array([1,2,0,1])
b=np.array([-5,-21,-10,11])

A_triang_sup = np.array([[0,-2,-1,-2],
                          [0,0,5,-9],
                          [0,0,0,-1],
                          [0,0,0,0]])

A_triang_inf = np.array([[0,0,0,0],
                         [-4,0,0,0],
                         [-9,0,0,0],
                         [8,3,3,0]])

A_traspuesta = np.array([[1,-4,-9,8],
                         [-2,-4,0,3],
                         [-1,5,8,3],
                         [-2,-9,-1,-3]])
A_diagonal= np.array([[1,0,0,0],
                      [0,-4,0,0],
                      [0,0,8,0],
                      [0,0,0,-3]])

def main():

    #Definición de matriz
    A = np.array([[ 1, -2, -1, -2],
                  [-4, -4,  5, -9],
                  [-9,  0,  8, -1],
                  [ 8,  3,  3, -3]])
# =============================================================================
#     C=np.array([[1,1,1],
#                [1,1,1],
#                [1,1,1]])
# =============================================================================

    print('Matriz A\n', A)
    print('es cuadrada\n?', esCuadrada(A))
    assert esCuadrada(A)==True
    print('triangular superior de A\n', triangSup(A))
    assert np.array_equal(triangSup(A), A_triang_sup)    
    print('triangular inferior de A\n', triangInf(A))
    print(np.array_equal(triangInf(A), A_triang_inf))
    assert np.array_equal(triangInf(A), A_triang_inf)    
    print('Diagonal de A\n', diagonal(A))
    assert np.array_equal(diagonal(A), A_diagonal)    
    print('Traza de A:\n', traza(A))
    assert traza(A)==2
    print('Traspuesta de A:\n', traspuesta(A))
    assert np.array_equal(traspuesta(A), A_traspuesta)    
    print('Es simetrica?\n',esSimetrica(A))
    assert esSimetrica(A)==False
# =============================================================================
#     print(f'calcular Ax con A={A} y x={x}\n', calcularAx(A, x))
#     assert np.array_equal(calcularAx(A,x),b)
# =============================================================================

if __name__ == "__main__":
    main()
    