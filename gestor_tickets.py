import csv
import os
from ticket import Ticket


class GestorTickets:
    def __init__(self, filename="tickets.csv"):
        self.filename = filename
        self.tickets = []
        self.next_id = 1
        self.load_tickets()

    def load_tickets(self):
        if not os.path.exists(self.filename):
            return

        with open(self.filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)  # Salta la fila de encabezados
            for row in reader:
                if row:
                    t_id = int(row[0])
                    ticket = Ticket(t_id, row[1], row[2], row[3], row[4])
                    self.tickets.append(ticket)
                    if t_id >= self.next_id:
                        self.next_id = t_id + 1

    def save_tickets(self):
        with open(self.filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Nombre", "Asunto", "Prioridad", "Estado"])
            for t in self.tickets:
                writer.writerow([t.ticket_id, t.name, t.subject, t.priority, t.status])

    def find_by_id(self, search_id):
        for t in self.tickets:
            if str(t.ticket_id) == search_id:
                return t
        return None

    # 1. Registrar información
    def add_ticket(self):
        print("\n========= REGISTRAR TICKET =========")
        name = input("Nombre de la solicitud: ")
        subject = input("Asunto del ticket: ")

        print("\nSeleccione la prioridad:")
        print("1. Urgente")
        print("2. Importante urgente")
        print("3. Importante no urgente")
        print("4. No importante urgente")
        print("5. No importante no urgente")

        priorities = {
            "1": "Urgente",
            "2": "Importante urgente",
            "3": "Importante no urgente",
            "4": "No importante urgente",
            "5": "No importante no urgente"
        }
        prio_opt = input("Opción de prioridad (1-5): ")
        priority = priorities.get(prio_opt, "No importante no urgente")

        new_ticket = Ticket(self.next_id, name, subject, priority)
        self.tickets.append(new_ticket)
        self.save_tickets()

        print(f"\nTicket registrado con éxito bajo el ID #{self.next_id}.")
        self.next_id += 1

    # 2. Consultar todos los registros
    def list_tickets(self):
        print("\n========= CONSULTAR TICKETS =========")
        if not self.tickets:
            print("No hay tickets registrados.")
            return

        for ticket in self.tickets:
            ticket.show_details()

    # 3. Buscar registro por ID
    def search_ticket_by_id(self):
        print("\n========= BUSCAR TICKET POR ID =========")
        if not self.tickets:
            print("No hay tickets registrados.")
            return

        search_id = input("Ingrese el ID del ticket a buscar: ")
        found = self.find_by_id(search_id)

        if found:
            found.show_details()
        else:
            print(f"No se encontró ningún ticket con el ID #{search_id}.")

    # 4. Actualizar estado del ticket
    def update_ticket_status(self):
        print("\n========= ACTUALIZAR ESTADO =========")
        if not self.tickets:
            print("No hay tickets registrados.")
            return

        search_id = input("Ingrese el ID del ticket a actualizar: ")
        found = self.find_by_id(search_id)

        if not found:
            print(f"No se encontró ningún ticket con el ID #{search_id}.")
            return

        found.show_details()
        print("\nSeleccione el nuevo estado:")
        print("1. Abierto")
        print("2. En proceso")
        print("3. Cerrado")

        statuses = {
            "1": "Abierto",
            "2": "En proceso",
            "3": "Cerrado"
        }
        status_opt = input("Opción de estado (1-3): ")
        if status_opt in statuses:
            found.status = statuses[status_opt]
            self.save_tickets()
            print(f"\nEstado actualizado a '{found.status}'.")
        else:
            print("Opción inválida. No se hicieron cambios.")

    # 5. Eliminar ticket
    def delete_ticket(self):
        print("\n========= ELIMINAR TICKET =========")
        if not self.tickets:
            print("No hay tickets registrados.")
            return

        search_id = input("Ingrese el ID del ticket a eliminar: ")
        found = self.find_by_id(search_id)

        if found:
            self.tickets.remove(found)
            self.save_tickets()
            print(f"\nTicket #{search_id} eliminado con éxito.")
        else:
            print(f"No se encontró ningún ticket con el ID #{search_id}.")
