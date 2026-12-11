print("========================================")
print("          MI CALCULADORA                ")
print("========================================")

while True:
    print("")
    print("¿Que operacion deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. division")
    print("5. Potencia")
    print("6. Radiacion")
    print("7. Salir")
    print("------------------------------")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        num1 = input("Ingresa el primer numero: ") 
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero: ")
        num2 = int(num2)
        print("El resultado de la suma es: ", num1 + num2)

    elif opcion == "2":
            num1 = input("Ingresa el primer numero: ") 
            num1 = int(num1)
            num2 = input("Ingresa el segundo numero: ")
            num2 = int(num2)
            print("El resultado de la resta es: ", num1 - num2)

    elif opcion == "3":
               num1 = input("Ingresa el primer numero: ") 
               num1 = int(num1)
               num2 = input("Ingresa el segundo numero: ")
               num2 = int(num2)
               print("El resultado de la multiplicacion es: ", num1 * num2)
   
    elif opcion == "4":
                   num1 = input("Ingresa el primer numero: ") 
                   num1 = int(num1)
                   num2 = input("Ingresa el segundo numero: ")
                   num2 = int(num2)
                   print("El resultado de la division es: ", num1 / num2)

    elif opcion == "5":
                    num1 = input("Ingresa el primer numero: ") 
                    num1 = int(num1)
                    num2 = input("Ingresa el segundo numero: ")
                    num2 = int(num2)
                    print("El resultado de la potencia es: ", num1 ** num2)

    elif opcion == "6":
                    num1 = input("Ingresa el primer numero: ") 
                    num1 = int(num1)
                    num2 = input("Ingresa el segundo numero: ")
                    num2 = int(num2)
                    print("El resultado de la radiacion es: ", num1 ** (1/num2) )

    elif opcion == "7":
            print("Gracias por usar la calculadora!")
            break

    else:
            print("Opcion incorrecta. Intenta nuevamente.")

print("=========================")
print("       ¡HASTA PRONTO!")
     