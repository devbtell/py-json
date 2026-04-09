import crud

def main():

    print("\n¡Bienvenido!")
    
    while True:
        print("\n--- OPCIONES ---")
        print("1 -> Listar productos")
        print("2 -> Actualizar datos")
        print("3 -> Agregar producto")
        print("4 -> Eliminar producto")
        print("0 -> Salir")

        opcion = input("\nSelecciona una opción: ")

        match opcion:
            case "1":
                print("\n--- LISTADO DE PRODUCTOS ---")
                crud.listar_productos()

            case "2":
                print("\n--- ACTUALIZAR DATOS ---")
                id = input("Introduce el Id del producto: ").upper()
                
                while True:
                    print("\n1 -> Actualizar stock")
                    print("2 -> Actualizar precio")
                    print("0 -> Salir")

                    opc = input("\nSelecciona una opción: ")

                    match opc:
                        case "1":
                            try:
                                new_stock = int(input("Introduce el nuevo stock: "))
                            except ValueError:
                                print("Valor inválido. No se actualizó el stock.")
                                return

                            if crud.actualizar_stock(id, new_stock):
                                print(f"{[id]} Stock actualizado.")
                            else:
                                print(f"ID {[id]} No encontrado.")

                        case "2":
                            try:
                                new_precio = float(input("Introduce el nuevo precio: "))
                            except ValueError:
                                print("Valor inválido. No se actualizó el precio.")
                                return

                            if crud.actualizar_precio(id, new_precio):
                                print(f"{[id]} precio actualizado.")
                            else:
                                print(f"ID {[id]} No encontrado.")

                        case "0":
                            break

                        case _:
                            print("\nOpción inválida.")

            case "3":
                print("\n--- AGREGAR PRODUCTO ---")
                nombre = input("Introduce el nombre del producto: ")

                try:
                    precio = float(input("Introduce el precio: "))
                    stock = int(input("Introduce el stock: "))
                except ValueError:
                    print("Datos numéricos inválidos. Registro cancelado.")
                    return

                new_id = crud.agregar_producto(nombre, precio, stock)
                print(f"Producto [{new_id} -> {nombre}] agregado correctamente.")

            case "4":
                print("\n--- ELIMINAR PRODUCTO ---")
                id = input("Introduce el Id del producto que deseas eliminar: ").upper()

                if crud.eliminar_producto(id):
                    print(f"{[id]} Producto eliminado.")
                else:
                    print(f"ID {[id]} No encontrado.")

            case "0":
                print("\n¡Hasta la proxima!")
                break

            case _:
                print("\nOpción inválida.")


if __name__ == "__main__":
    main()