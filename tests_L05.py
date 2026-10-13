import numpy as np
# funcinoes auxiliares
def norma(x,p):
    res=0
    modulo_x=abs(x)
    if p!= "inf": 
        for i in modulo_x:
            res+= i**p
        res = res ** (1/p)
    else:
        res=max(modulo_x)
    return res
def traspuesta(A):
    f,c=A.shape
    B=np.zeros((c,f), dtype=A.dtype)
    i=0
    while i<c:
        for j in range(0,f,1):
            B[i,j]=A[j,i]
        i+=1
    return B
def prod_interno(v,w):
    res = 0
    if (v.shape!=w.shape):
        return None
    for i in range (len(v)):
        res += v[i]*w[i]
    return res
def prod_matricial(A,B):
    f,c = A.shape
    n,m = B.shape
    if c!=n:
        return None
    C=np.zeros((f,m))
    for i in range (f):
        for k in range(m):
            suma=0
            for j in range(c):
                suma+=A[i,j]*B[j,i]
            C[i,k]=suma
    return C
            


#modulo ALC labo 5
def QR_con_GS(A,tol=1e-12,retorna_nops=False):
    n,c = A.shape
    if n!=c:
        return None
    Q_t = np.zeros((n,n))
    R = np.zeros((n,n))
    a1 = A[:,0]
    a1_norm = norma(a1,2)
    if a1_norm<tol:
        return None
    Q_t[0] = a1/a1_norm #aca lo guardo como fila 1 de Q traspuesta -> sera la columna 1 de Q
    R[0,0] = a1_norm
    for j in range (1,n):
        q_j_monio = A[:,j].copy()
        for k in range (j):
            R[k,j] = prod_interno(Q_t[k],q_j_monio)
            q_j_monio-=R[k,j]*Q_t[k] #prod?
        R[j,j]=norma(q_j_monio,2)
        if R[j,j]<tol:
            return None
        Q_t[j]=q_j_monio/R[j,j]
    return traspuesta(Q_t),R


def QR_con_HH(A,tol=1e-12,extras=False):
    m,n = A.shape
    if (m<n):
        return None
    R = A.copy()
    Q = np.eye(m)
    for k in range (n):
        x = R[k:m,k].copy()
        if abs(x[0])!=x[0]:
            x_monio = abs(x[0])
        else:
            x_monio = -x[0]
        alpha = x_monio * norma(x,2)
        e1=np.zeros(m-k)
        e1[0]=1
        u = x-alpha*e1
        if norma(u,2)>tol:
            u=u/norma(u,2)
            u_col = u.reshape(-1, 1)
            Hk = np.eye(m-k) - 2*prod_matricial(u_col, traspuesta(u_col))
            Hk_monio=np.eye(m)
            Hk_monio[k:,k:]=Hk
            R = prod_matricial(Hk_monio,R)
            Q=prod_matricial(Q,traspuesta(Hk_monio)) #no hace falta trasponer, es simetrica
    return Q,R

        
def calculaQR(A,metodo='RH',tol=1e-12):
    """
    A una matriz de n x n 
    tol la tolerancia con la que se filtran elementos nulos en R    
    metodo = ['RH','GS'] usa reflectores de Householder (RH) o Gram Schmidt (GS) para realizar la factorizacion
    retorna matrices Q y R calculadas con Gram Schmidt (y como tercer argumento opcional, el numero de operaciones)
    Si el metodo no esta entre las opciones, retorna None
    """

# Tests L05-QR:

import numpy as np

# --- Matrices de prueba ---
A2 = np.array([[1., 2.],
               [3., 4.]])

A3 = np.array([[1., 0., 1.],
               [0., 1., 1.],
               [1., 1., 0.]])

A4 = np.array([[2., 0., 1., 3.],
               [0., 1., 4., 1.],
               [1., 0., 2., 0.],
               [3., 1., 0., 2.]])

# --- Funciones auxiliares para los tests ---
def check_QR(Q,R,A,tol=1e-10):
    # Comprueba ortogonalidad y reconstrucción
    assert np.allclose(Q.T @ Q, np.eye(Q.shape[1]), atol=tol)
    assert np.allclose(Q @ R, A, atol=tol)

# --- TESTS PARA QR_by_GS2 ---
Q2,R2 = QR_con_GS(A2)
check_QR(Q2,R2,A2)

Q3,R3 = QR_con_GS(A3)
check_QR(Q3,R3,A3)

Q4,R4 = QR_con_GS(A4)
check_QR(Q4,R4,A4)

# --- TESTS PARA QR_by_HH ---
Q2h,R2h = QR_con_GS(A2)
check_QR(Q2h,R2h,A2)

Q3h,R3h = QR_con_HH(A3)
check_QR(Q3h,R3h,A3)

Q4h,R4h = QR_con_HH(A4)
check_QR(Q4h,R4h,A4)

# --- TESTS PARA calculaQR ---
# Q2c,R2c = calculaQR(A2,metodo='RH')
# check_QR(Q2c,R2c,A2)

# Q3c,R3c = calculaQR(A3,metodo='GS')
# check_QR(Q3c,R3c,A3)

# Q4c,R4c = calculaQR(A4,metodo='RH')
# check_QR(Q4c,R4c,A4)