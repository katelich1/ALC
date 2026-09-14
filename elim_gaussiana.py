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
    
    L = np.zeros((filas,columnas))
    U = np.zeros((filas,columnas))

    tol = 1e-15 # evitamos cancelaciones catastróficas

    for k in range (columnas-1): # A^(k) 
        pivote = Ac[k,k] #k es la fila pivote
        #si el pivote es nulo no puedo factorizar
        if abs(pivote)<tol: 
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
    
    
