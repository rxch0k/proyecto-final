from ticket import (
    add_ticket,
    list_tickets,
    search_ticket_by_id
)


def main():
    while True:
        print("\n====== SISTEMA DE CONTROL DE TICKETS ======")
        print("1. Registrar ticket")
        print("2. Consultar todos los tickets")
        print("3. Buscar ticket por identificador (ID)")
        print("4. Salir")

        option = input("\nSeleccione una opción: ")

        if option == "1":
            add_ticket()

        elif option == "2":
            list_tickets()

        elif option == "3":
            search_ticket_by_id()

        elif option == "4":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

        input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    main()
