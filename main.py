import os
from gestor_tickets import GestorTickets


def clear():
    os.system("cls" if os.name == "nt" else "clear")

def main():
    gestor = GestorTickets()

    option = ""
    while option != "6":
        clear()
        print("\n====== SISTEMA DE CONTROL DE TICKETS ======")
        print("1. Registrar ticket")
        print("2. Consultar todos los tickets")
        print("3. Buscar ticket por identificador (ID)")
        print("4. Actualizar estado de un ticket")
        print("5. Eliminar ticket")
        print("6. Salir")

        option = input("\nSeleccione una opción: ")
        clear()

        if option == "1":
            gestor.add_ticket()
        elif option == "2":
            gestor.list_tickets()
        elif option == "3":
            gestor.search_ticket_by_id()
        elif option == "4":
            gestor.update_ticket_status()
        elif option == "5":
            gestor.delete_ticket()
        elif option == "6":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

        input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    main()
