from sympy import symbols, solve


# 1. Determinante )

def determinante(A):
    n = len(A)
    if n == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]

    det = 0
    for j in range(n):
        subMatriz = []
        for i in range(1, n):
            filaSub = []
            for k in range(n):
                if k != j:
                    filaSub.append(A[i][k])
            subMatriz.append(filaSub)
        signo = (-1) ** j
        det += signo * A[0][j] * determinante(subMatriz)
    return det


# 2. Autovalores 

def autovalores(A):
    n = len(A)
    lam = symbols('λ') 

    # Paso 1: Construir B = A - λI
    B = []
    for i in range(n):
        fila = []
        for j in range(n):
            if i == j:
                fila.append(A[i][j] - lam)
            else:
                fila.append(A[i][j])
        B.append(fila)

    # Paso 2: Calcular el polinomio característico
    polinomio = determinante(B)

    # Paso 3: Resolver polinomio = 0
    raices = solve(polinomio, lam)
    return raices


# 2. Intersección de conjuntos

def interseccion_conjuntos(A, B):
    n = len(A)
    m = len(B)
    C = [0] * min(n, m)
    k = 0

    for x in A:
        for y in B:
            if x == y:
                existe = False
                for t in range(k):
                    if C[t] == x:
                        existe = True
                        break
                if not existe:
                    C[k] = x
                    k += 1

    return C[:k]



# 3. Unión de conjuntos

def union_conjuntos(A, B):
    n = len(A)
    m = len(B)
    C = [0] * (n + m)
    k = 0

    for x in A:
        C[k] = x
        k += 1

    for y in B:
        existe = False
        for t in range(k):
            if y == C[t]:
                existe = True
                break
        if not existe:
            C[k] = y
            k += 1

    return C[:k]


# 5. Máximo Común Divisor (MCD)

def mcd(a, b):
    if b == 0:
        return abs(a)
    return mcd(b, a % b)


# 6. Mínimo Común Múltiplo (MCM)

def mcm(a, b):
    return abs(a * b) // mcd(a, b)


# 7. Múltiplo de 9 

def multiplo_9(n):
    n = abs(n)
    if n < 10:
        return n in (0, 9)
    suma = sum(int(d) for d in str(n))
    return multiplo_9(suma)


# 8. Múltiplo de 7 

def multiplo_7(n):
    n = abs(n)
    if n < 10:
        return n in (0, 7)
    ultimo = n % 10
    resto = n // 10
    return multiplo_7(resto - 2 * ultimo)


# 9. Múltiplo de 11 

def multiplo_11(n, signo=1, suma=0):
    n = abs(n)
    if n == 0:
        return suma % 11 == 0
    digito = n % 10
    return multiplo_11(n // 10, -signo, suma + signo * digito)


# 10. Múltiplo de 17 

def multiplo_17(n):
    n = abs(n)
    if n < 17:
        return n in (0, 17)
    ultimo = n % 10
    resto = n // 10
    return multiplo_17(resto - 5 * ultimo)
