productos = ["laptop","mouse","teclado","audifonpos","monitor"]
precios = [2500,50,120,80,300]

carrito = []

def mostrarProductos():
    for i in range(len(productos)):
        print(f"{i+1}. {productos[i]} - ${precios[i]}")

def agregarProductosCarrito():
    mostrarProductos()
    opcion = int(input("Escoga el numero del producto: "))-1
    if opcion >= 0 and opcion < len(productos):
        carrito.append(precios[opcion])
        print(f"{productos[opcion]} -- Agregado exitosamente")
    else:
        print("Opcion invalida!!")

def verTotal():
    if carrito == 0:
        print("El carrito esta vacio!!")
    else:
        total = sum(carrito)
        print(f"El Total a pagar: ${total}")
    



def menu():
    while True:
        print("\nMENU TIENDA ONLINE TECH")
        print("Opciones:")
        print("| 1 | VER PRODUCTOS")
        print("| 2 | AGREGAR PRODUCTO A CARRITO")
        print("| 3 | VER EL TOTAL A PAGAR ")
        print("| 4 | SALIR")


        opcion = int(input("\nIngrese su opcion: "))

        if opcion == 1:
            mostrarProductos()
        elif opcion == 2 :
            agregarProductosCarrito()
        elif opcion == 3:
            verTotal()
        elif opcion == 4:
            print("Hasta la proxima...")
            break
        else:
            print("Opcion invalida!!")

