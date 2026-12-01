x = 1
y = 2.5
z = 1j

print(type(x))  # Salida: <class 'int'>
print(type(y))  # Salida: <class 'float'>
print(type(z))  # Salida: <class 'complex'>

positivo = 10
negativo = -5

complejo = 3 + 4j


xf = float(x)

print(type(xf))  # Salida: <class 'float'>
print(xf)  # Salida: 1.0

ye = int(y)

print(type(ye))  # Salida: <class 'int'>
print(ye)  # Salida: 2


entero = 5
flotante = 3.14

enteroComplejo = complex(entero)
flotanteComplejo = complex(flotante)

print(enteroComplejo)  # Salida: (5+0j)
print(type(enteroComplejo))  # Salida: <class 'complex'>
print(flotanteComplejo)  # Salida: (3.14+0j
print(type(flotanteComplejo))  # Salida: <class 'complex'>


import random

print(random.randrange(1, 10))  # Salida: un número aleatorio entre 1 y 10