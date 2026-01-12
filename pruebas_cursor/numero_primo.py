#Determinar si un número es primo
def es_primo(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limite = int(n ** 0.5) + 1
    for i in range(3, limite, 2):
        if n % i == 0:
            return False
    return True

import random
for _ in range(10):
    n = random.randint(0, 200)
    print(n, es_primo(n))