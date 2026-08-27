# Ej3
import numpy as np
# %%
print(1+3)
a=7
b=a+1
print("b= ",b)
# %%
# Vectores
v=np.array([1,2,3,-1])
w=np.array([2,3,0,5])
print("v + w = ", v+w)
print("2*v = ", 2*v)
print("v**2 = ", v**2)
# %%
# Matrices (ejecutar los comandos uno a uno para ver los resultados)
A = np.array([[1,2,3,4,5],[0,1,2,3,4],[2,3,4,5,6],[0,0,1,2,3],[0,0,0,0,1]])
print(A)
# A[filas,columnas]
# %%
print(A[0:2,3:5]) # filas 0 y 1, columnas 4 y 5
# %%
print(A[:2,3:]) # filas desde 0 hasta 2 sin incluir, nuevamente 0 y 1, columnas desde 3 sin incluir hasta el final, nuevamente 4 y 5

# %%
print(A[[0,2,4],:]) # filas 0, 2 y 4, todas las columnas

# %%
ind=np.array([0,2,4])
print(A[ind,ind]) # elementos de: fila 0 columna 0, fila 2 columna 2 y fila 4 columna 4

# %%
print(A[ind,ind[:,None]]) # ind[:,None] convierne [0,2,4] en una columna, entonces ind(fila) y ind[:,None] (columna) forman una malla de indices
                          # (0,0),(2,0),(4,0) ; (0,2),(2,2),(4,2) ; (0,4),(2,4),(4,4)

# Primer índice (filas): ind con forma (3,) (se interpreta como (1,3) para broadcasting)
# Segundo índice (columnas): ind_columna con forma (3, 1)
# Resultado después del broadcasting: ambos se convierten a (3, 3)
# Luego las filas que se van a seleccionar son 
# [[0, 2, 4], fila 0
# [0, 2, 4], fila 1
# [0, 2, 4]] fila 2
# Y las columnas son
# [[0, 0, 0], col 0
# [2, 2, 2], col 1
# [4, 4, 4]] col 2
# El resultado A[filas, columnas] toma cada par en la misma posición:
# Posición (0,0): fila=0, columna=0 → A[0,0] = 1
# Posición (0,1): fila=2, columna=0 → A[2,0] = 2
# Posición (0,2): fila=4, columna=0 → A[4,0] = 0

# Posición (1,0): fila=0, columna=2 → A[0,2] = 3
# Posición (1,1): fila=2, columna=2 → A[2,2] = 4
# Posición (1,2): fila=4, columna=2 → A[4,2] = 0

# Posición (2,0): fila=0, columna=4 → A[0,4] = 5
# Posición (2,1): fila=2, columna=4 → A[2,4] = 6
# Posición (2,2): fila=4, columna=4 → A[4,4] = 1



# %%
# Numeros complejos
# j es la unidad imaginario (i)
print(1j*1j)
print((1+2j)*1j)

# %%
# Ejercicio 4:
# Encontrar los coeficientes de la parabola y = ax2 + bx + c que pasa por los puntos (1, 1), (2,2) y (3,0). 
# Verificar el resultado obtenido usando Python. 
# Graficar los puntos y la parabola aprovechando el siguiente codigo:
import numpy as np
import matplotlib . pyplot as plt #libreria para graficar 
# # Aca, crear la matriz y resolver el sistema para calcular a,b y c.
A = np.array([
    [1, 1, 1],
    [4, 2, 1],
    [9, 3, 1]
])

b = np.array([1, 2, 0])
sol = np.linalg.solve(A, b)
a_coef, b_coef, c_coef = sol

xx = np.array ([1 ,2 ,3]) 
yy = np.array ([1 ,2 ,0]) 
x = np. linspace(0,4,100) #genera 100 puntos equiespaciados entre 0 y 4. 
f = lambda t: a_coef*t**2+b_coef*t+c_coef #esto genera una funcion f de t. 
plt . plot (xx ,yy, '*') 
plt . plot (x, f (x)) 
plt .show()
# %%
# EJERCICIO 19 - verificación de inversas
import sympy as sp
import numpy as np
print(sp.__version__)
theta = sp.symbols('theta')
A1 = np.array([
    [1,1,1],
    [0,1,1],
    [0,0,1]
])
theta = np.pi/3  # 60 grados

A2 = np.array([
    [np.cos(theta),-np.sin(theta),0],
    [np.sin(theta),np.cos(theta),0],
    [0,0,1]
])

A3 = np.array([
    [1,0,-1,0],
    [0,0,1,0],
    [2,1,-2,3],
    [3,1,-1,3]
])

A4 = np.array([
    [2,1,3,1,2],
    [0,5,-1,8,2],
    [0,0,0,1,2],
    [0,0,0,1,2],
    [0,0,0,0,2]
])

matrices = [A1,A2,A3,A4]
a11, a22, a33 = sp.symbols('a11 a22 a33')
for i, A in enumerate(matrices, start=1):
    print(f"\nMatriz A{i} =\n{A}")
    
    try:
        A_inv = np.linalg.inv(A)
        print(f"Inversa A{i}^-1 =\n{A_inv}")
        
        # verificación
        print("Chequeo A * A_inv ≈ I:",
              np.allclose(A @ A_inv, np.eye(A.shape[0])))
    
    except np.linalg.LinAlgError:
        print("No es inversible")


# %%
# Ejercicio 21 - Escribir funciones que realicen:
# a) Calcular la traza de una matriz
def traza(A):
    r,c = A.shape
    if (r!=c):
        return "No se puede calcular"
    else:
        suma = 0
        for i in range (r):
            suma += A[i,i]
        return suma
# b) Calcular la sumatoria de todos los elementos de una matriz
def sumatoria(A):
    suma=0
    r,c = A.shape
    for i in range (r):
        for j in range (c):
            suma+=A[i,j]
    return suma

def sumatoria2(A):
    return sum(sum(fila) for fila in A)
# c) Determinar si la sumatoria de elementos positivos es mayor que la sumatoria (en módulo) de los elementos negativos de una matriz
def comparar_sumas(A):
    suma_pos=0
    suma_neg=0
    r,c=A.shape
    for i in range(r):
        for j in range(c):
            if A[i,j]>=0:
                suma_pos+=A[i,j]
            else:
                suma_neg+=abs(A[i,j])
    return (suma_pos>suma_neg)

def comparar_sumas2(A):
    suma_pos = A[A >= 0].sum()      # Suma de elementos ≥ 0
    suma_neg = abs(A[A < 0]).sum()  # Suma de valores absolutos de negativos
    return suma_pos > suma_neg