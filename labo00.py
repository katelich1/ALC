import numpy as np
import matplotlib.pyplot as plt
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
    B=np.zeros((c,f), dtype=A.dtype)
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
    f,c=A.shape
    B=np.zeros((f,1), dtype=A.dtype)
    i=0
    acum=0
    while i<f:
        for j in range(0,c,1):
            acum+=A[i,j]*x[j,0]
        B[i,0]=acum
        acum=0
        i+=1
    return B
#ej9
def intercambiarFilas(A,i,j):
    f,c=A.shape
    fila_i=np.zeros((1,c),dtype=A.dtype)
    fila_j=np.zeros((1,c),dtype=A.dtype)
    for k in range (0,c,1):
        fila_i[0,k]=A[i,k]
        fila_j[0,k]=A[j,k]
    A[i]=fila_j
    A[j]=fila_i
    return A

# =============================================================================
# forma mas eficiente:
# def intercambiar_filas(A, i, j):
#     A[[i,j]] = A[[j,i]]       
# =============================================================================
#ej10
def sumar_fila_multiplo(A,i,j,s):
    A[i]=A[i]+A[j]*s
    return A
#ej11
def esDiagonalmenteDominante(A):
    filas,col=A.shape
    i=0
    suma=0
    while i<filas:
        abs_diag=abs(A[i,i])
        for j in range (0,col,1):
            suma+=abs(A[i,j])
        if abs_diag<=suma:
            return False
        i+=1
    return True
#%%ej12
v=np.array([1,2,3,4])
#%%
def matrizCirculante(v):
    n=len(v)
    A=np.zeros((n,n),dtype=v.dtype)
    w=v.copy()
    A[0]=v
    i=0
    j=1
    while j<n:
        while i<j:
            w[i]=v[n-j+i]
            i+=1
        while i<n:
            w[i]=A[j-1,i-1]
            i+=1
        A[j]=w
        i=0
        j+=1
    return A
print(matrizCirculante(v))
#%%ej13
def matrizVandermonde(v):
    n=len(v)
    V=np.ones((n,n),dtype=v.dtype)
    i=1
    while i<n:
        for j in range(1,n,1):
            V[i,j]=v[i]**j
        i+=1
    return V

#%%ej14
# en fibo Fn+1=Fn + Fn-1, matricialmente es:
#    (Fn+1   (1 1  (Fn 
#     Fn ) =  1 0)  Fn-1)
# o sea primera fila queda Fn+ Fn-1 y 2da fila queda Fn, igual a (Fn+1,Fn) checkkk
def fibonacciMatricial(n):
    M = np.array([[1,1],[1,0]])
    F0=0
    F1=1
    vector=np.array([F1,F0])
    for i in range (0,n-1,1):
        FK=M[0,0]*vector[0] + M[0,1]*vector[1]
        Fk=M[1,0]*vector[0]+M[1,1]*vector[1]
        vector=[FK,Fk]
    return vector[0], vector[1] #Fn+1, Fn

## numero aureo calcula cuantos terminos o pasos de la sucesion de fibonacci hago hasta el paso n, Fn+1/ Fn
## cociente entre 2 fibonaccis sucesivos tan avanzados como n lo permita
def numeroAureo(n):
    FN,Fn = fibonacciMatricial(n)
    return FN/Fn
#r es raw string, plt usa latex y asi con \ y % lee bien los simbolos
print(numeroAureo(10))
print(matrizVandermonde(v))        
ns=range(1,30) #lista de rangos de valores n
phis=[numeroAureo(n) for n in ns] #el calculo de sus numeros aureos correspondientes a cada n
phi_real=(1+np.sqrt(5))/2
plt.figure(figsize=(8,5))
plt.plot(ns,phis,'o-',label=r'Estimacion de $\phi$')
plt.axhline(phi_real,color='red',linestyle='--', label=r'$\phi$ real $\approx 1.618$')
plt.xlabel('n pasos de la sucesión')
plt.ylabel(r'$F_{n+1}/F_n$')
plt.title(r'Convergencia de $F_{n+1}/F_n$ al numero aureo')
plt.legend()
plt.grid(True)
plt.show()
#%%
#ej15
def matrizFibonacci(n):
    A=np.zeros((n,n),dtype=int)
    i=0
    while i<n:
        for j in range (n):
            _,Fij= fibonacciMatricial(i+j)
            A[i,j]=Fij
        i+=1
    return A
# funciona para matrices chicas pero es muy complejo! mejor lo siguiente:
# hago una lista ITERATIVA(NO recursiva) con los fibos que necesitare, y luego indexo sobre esa lista

# para matriz n*n, el ultimo aij que necesito es a(n-1)(n-1) es decir (n-1)+(n-1)=2(n-1)=2n-2 --> ultimo fibo que necesito, para incluirlo +1
def matrizFiboEficiente(n):
    F0=0
    F1=1
    listaFibo = [F0,F1]
    for i in range (2,2*n-1):
        listaFibo.append(listaFibo[i-1]+listaFibo[i-2]) #calculo con los 2 que ya tengo
    A=np.zeros((n,n),dtype=int)
    i=0
    while i<n:
        for j in range(n):
            A[i,j]=listaFibo[i+j]
        i+=1
    return A
print(matrizFiboEficiente(4))
#%% ej16
def matrizHilbert(n):
    A=np.zeros((n,n),dtype=float)
    i=0
    while i<n:
        for j in range (n):
            A[i,j]=1/(i+j+1)
        i+=1
    return A
print(matrizHilbert(4))
#%%
# ej17
# no me dejan usar np.linspace..., vamos a generar 100 puntos a mano
def equiespaciados(a,b,n):
    dis = (b-a)/(n-1) # distancia entre puntos consecutivos
    return np.array([a+ j*dis for j in range(n)]) # lista con n puntos, en cada uno avanzo la distancia calculada para que sean equiespaciados
# generar n puntos implica hacer n-1 sumas y 1 division --> O(n)
# en memoria guardo n puntos --> O(n)
# crece linealmente con n

# manera ineficiente, hago i multiplicaciones para construir x^i por cada grado, me queda una sumatoria desde i=0 hasta grado k de i = k(k+1)/2 = O(k^2):
def evaluarPolinomioInef(coefs,x):
    n=len(coefs)
    grado=n-1 # el ultimo valor es el término independiente
    res=0
    for i, c in enumerate(coefs): # k grados
        potencia = grado - i #exponente de este término
        valor_potencia = 1
        for _ in range (potencia): # acá están las i multiplicaciones
            valor_potencia = valor_potencia * x
        res += c*valor_potencia
    return res
    
# manera eficiente:
# método HORNER: factorizar el polinomio de afuera hacia adentro, por ej:
    # x^3 -2x^2 + 3x - 4 ---> ((x-2)x+3)x-4
# algoritmo: empezas con el coeficiente lider, lo multiplicas por x y le sumas el siguiente coeficiente, asi hasta el último.
# cada paso es una multiplicación + una suma, reutilizo el resultado del paso anterior, no recalculo potencias desde 0
def evaluarPolinomio(coefs,x):
    res=0
    for c in coefs: # recorro los coefs de mayor a menor como hace Horner
        res = res*x + c # acumulo con una sola multiplicación y suma en cada uno de los k pasos --> O(k)
        # obs: en la ultima vuelta sumo c y no se multiplica mas --> es el término independiente
    return res

def evaluarEnRango(coefs, puntos):
    return np.array([evaluarPolinomio(coefs,x) for x in puntos])
# evaluar polinomio de grado k en n puntos con Horner implica n*k multiplicaciones y n*k sumas ---> O(n*k) con k cte queda O(n)
# para guardar los resultados necesito un array de n elementos ---> O(n)
# nuevamente, crece linealmente con n
# obs: si calculara cada potencia x^i con x**i por separado tendría + multiplicaciones por punto, pero eso depende de la constante, no del orden, asi que sigue siendo O(n)
# si además recalculara x^i desde x*x*...*x i veces sin usar potencia, el costo por punto crece con k
# para + eficiencia: usando Horner se reduce las multiplicaciones por evaluación, pasa de O(k^2) a O(k)
# si vectorizamos con np.polyval se evita el loop (Horner en C vectorizado y compilado, evita el loop de Python interpretado)
p1 = [1, -1, 1, -1, 1, -1]        # x^5 - x^4 + x^3 - x^2 + x - 1
p2 = [1, 0, 3]                     # x^2 + 3
p3 = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -2]   # x^10 - 2  (10 ceros entre el 1 y el -2)
puntos = equiespaciados(-1,1,100)
y1 = np.array([evaluarEnRango(p1,puntos)])
y2 = np.array([evaluarEnRango(p2,puntos)])
y3 = np.array([evaluarEnRango(p3,puntos)])


# ahora usando lo que hice previamente!! ej13 matriz de Vandermonde, ej 6 trasponer y ej 8 calcular Ax
# evaluar un polinomio en varios puntos a la vez == producto matriz-vector
# ahora necesitamos los coeficientes en orden ASCENDENTE, al revés que antes
q1 = np.array(list(reversed(p1))) # equivale a hacer np.array(p1[::-1])
q2 = np.array(list(reversed(p2)))
q3 = np.array(list(reversed(p3)))
M = traspuesta(matrizVandermonde(puntos))
# al trasponer, cada fila (en vez de columna) corresponde a un punto
# ahora en cada fila, tengo las potencias necesarias de cada punto a evaluar
# me falta nomás multiplicar por los coefs
y1 = calcularAx(M, q1)
y2 = calcularAx(M, q2)
y3 = calcularAx(M, q3)
# complejidad: al tener n=100 puntos, Vandermonde arma una matriz de nxn, o sea necesita memoria O(n^2), cuando solo voy a usar las primeras (grado+1) filas
# para mejorar esto, puedo indexar para quedarme solo lo necesario:
def evaluarPolinomioVandermonde(coefs,puntos):
    grado = len(coefs)-1
    V_completa = matrizVandermonde(puntos)
    V_reducida = V_completa[0:grado+1,:]
    V_t = traspuesta(V_reducida)
    return calcularAx(V_t, coefs)
r1 = evaluarPolinomioVandermonde(q1, puntos)
r2 = evaluarPolinomioVandermonde(q2, puntos)
r3 = evaluarPolinomioVandermonde(q3, puntos)

#%%
#Testeo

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
X=np.array([[1],[0],[2],[1]])
Ax=np.array([[-3],[-3],[6],[11]])
A_filas = np.array([[-4,-4,5,-9],
                    [1,-2,-1,-2],
                    [-9,0,8,-1],
                    [8,3,3,-3]])
A_10=np.array([[-2,-8,3,-13],
               [1,-2,-1,-2],
               [-9,0,8,-1],
               [8,3,3,-3]])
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
    #print('triangular superior de A\n', triangSup(A))
    assert np.array_equal(triangSup(A), A_triang_sup)    
    #print('triangular inferior de A\n', triangInf(A))
    #print(np.array_equal(triangInf(A), A_triang_inf))
    assert np.array_equal(triangInf(A), A_triang_inf)    
    #print('Diagonal de A\n', diagonal(A))
    assert np.array_equal(diagonal(A), A_diagonal)    
    #print('Traza de A:\n', traza(A))
    assert traza(A)==2
    #print('Traspuesta de A:\n', traspuesta(A))
    assert np.array_equal(traspuesta(A), A_traspuesta)    
    print('Es simetrica?\n',esSimetrica(A))
    assert esSimetrica(A)==False
    #print(f'calcular Ax con A={A} y x={X}\n', calcularAx(A, X))
    assert np.array_equal(calcularAx(A,X),Ax)
    assert np.array_equal(intercambiarFilas(A,0,1),A_filas)
    assert np.array_equal(sumar_fila_multiplo(A, 0, 1, 2),A_10)
##falta testear desde el 11

if __name__ == "__main__":
    main()
    