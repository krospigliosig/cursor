# Función que recibe una operación y dos números y devuelve el resultado
# Debe continuar pidiendo input hasta que el usuario ingrese 'salir'
def calculadora():
    while True:
        operacion = input("Ingrese la operación: ")
        if operacion == "salir":
            break
        
        # Validar que la operación sea válida antes de pedir los números
        if operacion not in ["+", "-", "*", "/"]:
            print("Operación no válida")
            continue
        
        # Solo pedir números si la operación es válida
        numero1 = float(input("Ingrese el primer número: "))
        numero2 = float(input("Ingrese el segundo número: "))
        
        if operacion == "+":
            print(f"{numero1} + {numero2} = {numero1 + numero2}")
        elif operacion == "-":
            print(f"{numero1} - {numero2} = {numero1 - numero2}")
        elif operacion == "*":
            print(f"{numero1} * {numero2} = {numero1 * numero2}")
        elif operacion == "/":
            if numero2 == 0:
                print("Error: No se puede dividir entre cero")
            else:
                print(f"{numero1} / {numero2} = {numero1 / numero2}")

calculadora()