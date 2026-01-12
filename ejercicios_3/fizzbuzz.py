# Función que recorre números del 1 al 50
# Si el número es divisible por 3, imprimir "Fizz"
# Si el número es divisible por 5, imprimir "Buzz"
# Si el número es divisible por 3 y 5, imprimir "FizzBuzz"
# Si el número no es divisible por 3 ni 5, imprimir el número
def fizzbuzz():
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz()