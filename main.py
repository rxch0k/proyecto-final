import os
import shutil  # borrar antes de entrega, solo para pruebas
from gestor_tickets import GestorTickets


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def main():
    gestor = GestorTickets()

    option = ""
    while option != "7":
        try:
            clear()
            print("\n====== SISTEMA DE CONTROL DE TICKETS ======")
            print("1. Registrar ticket")
            print("2. Eliminar ticket")
            print("3. Visualizar tickets")
            print("4. Buscar ticket por identificador (ID)")
            print("5. Actualizar estado y anotaciones de un ticket")
            print("6. Ver resumen de tickets")
            print("7. Salir")

            option = input("\nSeleccione una opción: ").strip()
            clear()

            if option == "1":
                gestor.add_ticket()
            elif option == "2":
                gestor.delete_ticket()
            elif option == "3":
                gestor.list_tickets()
            elif option == "4":
                gestor.search_ticket_by_id()
            elif option == "5":
                gestor.update_ticket_status()
            elif option == "6":
                gestor.summary()
            elif option == "7":
                print("Saliendo del sistema...")
                break

            # ---- borrar bloque antes de entrega, solo pruebas
            elif option == "8":
                if os.path.exists(gestor.filename):
                    os.remove(gestor.filename)
                gestor.tickets = []
                gestor.next_id = 1

                base_dir = os.path.dirname(os.path.abspath(__file__))
                pycache_dir = os.path.join(base_dir, "__pycache__")
                if os.path.exists(pycache_dir):
                    shutil.rmtree(pycache_dir)

                print("Archivo CSV y cache eliminados.")
            # ----

            else:
                print("Opción inválida. Intente nuevamente.")

            input("\nPresione Enter para continuar...")

        except KeyboardInterrupt:
            print("\n\nEjecución interrumpida por el usuario. Saliendo...")
            break
        except Exception as e:
            print(f"\nError inesperado en el sistema: {e}")
            input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    main()