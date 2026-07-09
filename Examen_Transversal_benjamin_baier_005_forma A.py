def validar_precio(precio):
    try:
        numero = int(precio)

        if numero > 0:

            return True
        else:
          return False
    except ValueError:

        return False
def validar_texto(texto:str):

    if len(texto) > 0:

        return True

    return False
def eliminar_producto(inventario):
    if not inventario:
        print("El inventario está vacío.")
        return
    codigo_buscar = input("Ingrese el código del producto a eliminar: ").strip()
    codigo_encontrado = buscar_producto(inventario, codigo_buscar)
    if codigo_encontrado is None:
        print("ERROR: El código no existe en el sistema.")
        return
    producto = inventario[codigo_encontrado]
    confirmacion = input(f"¿Seguro que desea eliminar '{producto['nombre']}'? (si/no): ").strip().lower()
    if confirmacion == "si":
        del inventario[codigo_encontrado]
        print("Producto eliminado exitosamente.")
    else:
        print("Operación cancelada.")
def buscar_producto(inventario, codigo: str):
    if codigo in inventario:
        return codigo

    return None
def agregar_producto(inventario):
    codigo = input("Ingrese código único: ").strip()
    if buscar_producto(inventario, codigo) is not None:

        print("ERROR: Este código ya existe en el sistema.")

        return
    pregunta_juego()
def pregunta_juego():
  while True: #la consola
    texto=input("ingresa la consola a la que pertenece: ").strip().lower()
    if validar_texto(texto)==True:
      print("consola valida")#borrar mas tarde son de preba
      texto=False
      break
    else:
      print("ingrese un nombre valido")
      print("")
  while True: #el titulo
    texto=input("ingresa el titulo del juego: ").strip().lower()
    if validar_texto(texto)==True:
      print("titulo valido")#borrar mas tarde son de preba quiza ya no
      texto=False
      break
    else:
      print("ingrese un nombre valido")
      print("")
  while True: #plataforma
    texto=input("ingresa la plataforma del juego: ").strip().lower()
    if validar_texto(texto)==True:
      print("plataforma valida")#borrar mas tarde son de preba quiza ya no
      texto=False
      break
    else:
      print("ingrese una plataforma valido")
      print("")
  while True: #precio
    valor=input("ingresa el valor del juego: ").strip()
    if validar_precio(valor)==True:
      print("valor correcto")
      valor=False
      break
    else:
        print("ingresa un valor entero y mayor a 0")
  while True: #editor
    texto=input("ingresa el editor del juego: ").strip().lower()
    if validar_texto(texto)==True:
      print("editor correcto")#borrar mas tarde son de preba quiza ya no
      texto=False
      break
    else:
      print("ingrese un editor valido")
      print("")
  while True:#stock
    valor=int(input("ingresa el stock del juego: "))
    if valor >=0:
      print("stock correcto")
      
      break
    else:
        print("ingresa un numero de stock entero y mayor a 0")
  while True:#clasificasion
    texto=input("ingresa a la clasificacion a la que pertenece('E', 'T' o 'M'): ").strip().lower()
    if texto==("e") or texto==("t") or texto==("m"):
        print("clasificacion correcta")
        break
    else:
        print ("ingresa alguna de las clasificaciones validas('E', 'T' o 'M')")
  while True:#multiplayer
    texto=input("ingresa si el juego es multiplayer(y/n)").strip().lower()
    if texto==("n").lower():
        print("clasificacion correcta")
        break
    elif texto==("y").lower():
        print("clasificacion correcta")
        break
    else:
        print ("ingresa alguna de las clasificaciones validas('y' o 'n')")
def leer_opcion():
    base_de_datos_producto={}
    while True:
      print("="*20)
      print("Menu de inicio")
      print("="*20)
      print("1_ Stock por plataforma")
      print("2_ Búsqueda de juegos por rango de precio")
      print("3_ Actualizar precio de juego")
      print("4_ Agregar juego")
      print("5_ Eliminar juego")
      print("6_ Salir")
      opcion=input("que opcion elegira: ").strip()
      match opcion:
        case "1":
          agregar_producto(base_de_datos_producto)
        case "2":
          {base_de_datos_producto}
        case "3":
           print("a")
           print(""*50)
        case "4":
           print("a")
           print(""*50)
        case "5":
           print("a")
           print(""*50)
        case "6":
           print("Programa finalizado")
           break  
leer_opcion()

        


