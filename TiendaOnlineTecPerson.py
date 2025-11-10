#Creacion listas
productos = ["laptop","mouse","teclado","audifonpos","monitor"]
precios = [2500,50,120,80,300]

carrito = []
#Creacion funciones
def mostrarProductos():
    for i in range(len(productos)):
        print(f"{i+1}. {productos[i]} - ${precios[i]}")

def agregarProductosCarrito():
    mostrarProductos()
    opcion = int(input("Escoga el numero del producto: "))-1
    if opcion >= 0 and opcion < len(productos):
        carrito.append(productos[opcion])
        carrito.append(precios[opcion])
        print(f"{productos[opcion]} -- Agregado exitosamente")
    else:
        print("Opcion invalida!!")

def verTotal():
    if len(carrito) == 0:
        print("El carrito esta vacio!!")
    else:
        total = sum(carrito[1::2])
        print(f"El Total a pagar: ${total}")
#Solicitud sobre comprador o admin
def solicitud():
    admin = "Daniel"
    contraAdmin = "1033724" 
    tipo = input("Es usted admin? (s/n)").lower()
    if tipo == "s":
        user = input("Porfavor ingrese el user de admin: ")
        validacion = input("Ingrese la contrasena: ")
        if user == admin and validacion == contraAdmin:
            print(f"Bienvenido {admin}")
            return True
    return False

def agregarProductosInventario():
    cant = int(input("Cuantos productos desea agregar: "))
    for i in range (cant):
        producto = input("Ingrese el nombre del producto: ")
        productos.append(producto)
        precio = float(input(f"Ingrese el precio del producto {producto}"))
        precios.append(precio)

def eliminarProductoInventario():
    mostrarProductos()
    try:
        producto = int(input("Ingresa el producto a eliminar")) -1
    except ValueError:
        print("Entrada invalida!!")
        return
    
    if producto >= 0 and producto < len(productos):
        nombre = productos.pop(producto)
        precios.pop(producto)
        print(f"Producto {nombre} -- ELIIMINADO EXITOSAMENTE")
    else:
        print("Producto invalido!!")

def mostrarCarrito():
    if not carrito:
        print("El carrito esta vacio!!")
        return
    
    for i in range(0,len(carrito),2):
        nombre = carrito[i]
        precio = carrito[i+1]
        print(f"{(i//2)+1}. {nombre} - ${precio}")
    
def eliminarProductoCarrito():
    mostrarCarrito()
    if not carrito:
        return
    try:
        opcion= int(input("Ingresa el numero del producto a eliminar: "))-1
    except:
        print("Entrada invalida!!")
        return
    
    aux = opcion * 2
    if aux >= 0 and aux < len(carrito):
        nombre = carrito.pop(aux)
        precio = carrito.pop(aux)
        print(f"Producto {nombre}-- ELIIMINADO EXITOSAMENTE DEL CARRITO")
    else:
        print("Producto invalido!!")


#Creacion de menu para terminal

def menu():
    while True:
        print("\nMENU TIENDA ONLINE TECH")
        print("Opciones:")
        print("| 1 | VER PRODUCTOS")
        print("| 2 | AGREGAR PRODUCTO A CARRITO")
        print("| 3 | VER EL TOTAL A PAGAR ")
        print("| 4 | AGREGAR PRODUCTO AL INVENTARIO ") #
        print("| 5 | ELIMINAR PRODUCTO DEL INVENTARIO ")#
        print("| 6 | ELIMINAR PRODUCTO DEL CARRITO ")#
        print("| 7 | SALIR")

        try:
            opcion = int(input("\nIngrese su opcion: "))
        except:
            print("Entrada invalida!!")

        if opcion == 1:
            mostrarProductos()
        elif opcion == 2 :
            agregarProductosCarrito()
        elif opcion == 3:
            verTotal()
        elif opcion == 4:
            if solicitud():
                agregarProductosInventario()
            else:
                print("Usted no tiene permiso para modificar el inventario!!")
        elif opcion == 5:
            if solicitud():
                eliminarProductoInventario()
            else:
                print("Usted no tiene permiso para modificar el inventario!!")
        elif opcion == 6:
            eliminarProductoCarrito()
        elif opcion == 7:
            print("Hasta la proxima...")
            break
        else:
            print("Opcion invalida!!")

