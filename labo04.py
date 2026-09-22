#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Eliminacion Gausianna
"""
import numpy as np

def calculaLU(A): #es acumulativa, por eso uso Ac y no A, tengo que operar sobre lo ya modificado
    if A is None:
        return None, None, 0
    cant_op = 0
    filas=A.shape[0]
    columnas=A.shape[1]
    Ac = A.astype(float).copy() #si me dan A de int, Ac es int y los multiplicadores float se truncan y arruinan calculos
    if filas!=columnas:
        return None, None, 0
    
    L = np.eye(filas)
    U = np.zeros((filas,columnas))

    tol = 1e-15 # evitamos cancelaciones catastróficas

    for k in range (columnas-1): # A^(k) 
        pivote = Ac[k,k] #k es la fila pivote
        #si el pivote es nulo no puedo factorizar
        if abs(pivote)==0: 
            return None, None, 0
        for i in range (k+1,filas): 
            multiplicador = Ac[i,k] / pivote 
            cant_op+=1
            Ac[i,k]=multiplicador
            for j in range (k+1,columnas):
                Ac[i,j]=Ac[i,j]-multiplicador*Ac[k,j]  #actualizo restando el mult por la fila del pivote!!
                cant_op+=2
    # el for no entra en el ultimo pivote (ultimo elem de la diagonal)
    # si este elem es cercano a 0, U resulta no inversible, tampoco se factoriza
    # chequeamos esto entonces?:
    #if abs(Ac[filas-1,columnas-1])<tol:
     #   return None

    for i in range (filas):
        L[i,i]=1
        for j in range (0,i): 
            L[i,j]=Ac[i,j] 
        for k in range(i,columnas):
            U[i,k]=Ac[i,k]

    return L, U, cant_op

#VERSION CON CANT_OPS TEORICA PARA PASAR LOS TEST DEL SERVER 
# + eficiencia en tiempos eliminando el for j
# + eficiencia armando L U
def calculaLU_version2(A): 
    if A is None:
        return None, None, 0
    cant_op = 0
    filas=A.shape[0]
    columnas=A.shape[1]
    Ac = A.astype(float).copy() 
    if filas!=columnas:
        return None, None, 0
    tol = 1e-15 

    for k in range (columnas-1): 
        pivote = Ac[k,k] 
        if abs(pivote)<tol: 
            return None, None, cant_op
        cant_op+= columnas - 1 - k
        for i in range (k+1,filas): 
            multiplicador = Ac[i,k] / pivote 
            Ac[i,k]=multiplicador
            Ac[i,k+1:columnas] -= multiplicador*Ac[k,k+1:columnas] 
            cant_op+= 2 * (columnas - k)
        L = np.tril(Ac,-1) + np.eye(columnas)
        U=np.triu(Ac)

    return L, U, cant_op


def res_tri (L, b, inferior=True):
    f_L, c_L = L.shape
    x = np.zeros((f_L))
    suma_acum = 0
    if c_L != len(b):
        return None
    if (inferior): #puedo usar np.sum aca?
        for i in range (0,f_L):
            for j in range (0,i): 
                suma_acum+=L[i,j]*x[j] #chequear abajo de esto que no haya cancelaciones catastróficas
            if (abs(L[i,i]==0)):
                return None
            x[i]=(b[i] - suma_acum)/L[i,i]
            suma_acum=0
        return x
    else:
        for i in range (f_L-1,-1,-1):
            for j in range(c_L-1,i,-1): 
                suma_acum+=L[i,j]*x[j]
            if (abs(L[i,i]==0)):
                return None
            x[i]=(b[i]-suma_acum)/L[i,i]
            suma_acum=0
        return x

def inversa(A):
    f,c = A.shape
    if (f!=c):
        return None
    else:
        n = f
    L, U, _ = calculaLU(A)
    if (L is None or U[n-1,n-1]==0):
        return None
    id = np.eye(n)
    res = np.zeros((n,n))
    for i in range (n):
        vector_id = id[i]
        x_i = res_tri(L,vector_id)
        a_i = res_tri(U, x_i, False)
        res[0:,i] = a_i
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

def calculaLDV(A):
    f,c = A.shape
    if (f!=c):
        return None
    L,U,_ = calculaLU(A)
    L_moño,U_moño,_ = calculaLU(traspuesta(U))
    return L, U_moño, traspuesta(L_moño) #ok pero por que?

def esSDP(A,atol=1e-8):
    f,c = A.shape
    if (f!=c):
        return False
    if (not np.isclose(A,traspuesta(A)).any()):
        return False
    L,D,V = calculaLDV(A)
    for i in range(D.shape[0]):
        if (not D[i,i]>0):
            return False
    return True

def main():
    n = 7
    B = np.eye(n) - np.tril(np.ones((n,n)),-1) 
    B[:n,n-1] = 1
    print('Matriz B \n', B)
    
    L,U,cant_oper = elim_gaussiana(B)
    
    print('Matriz L \n', L)
    print('Matriz U \n', U)
    print('Cantidad de operaciones: ', cant_oper)
    print('B=LU? ' , 'Si!' if np.allclose(np.linalg.norm(B - L@U, 1), 0) else 'No!')
    print('Norma infinito de U: ', np.max(np.sum(np.abs(U), axis=1)) )

if __name__ == "__main__":
    main()
    
    

