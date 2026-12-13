class Ticket:
    def __init__(self, ticket_id, name, subject, priority):
        self.ticket_id = ticket_id
        self.name = name
        self.subject = subject
        self.priority = priority

    def show_details(self):
        print("\n==========================================")
        print(f"ID del Ticket: #{self.ticket_id}")
        print(f"Nombre de solicitud: {self.name}")
        print(f"Asunto: {self.subject}")
        print(f"Prioridad: {self.priority}")
        print("==========================================")


tickets = []
next_id = 1


# 1. Registrar información
def add_ticket():
    global next_id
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

    new_ticket = Ticket(next_id, name, subject, priority)
    tickets.append(new_ticket)

    print(f"\nTicket registrado con éxito bajo el ID #{next_id}.")
    next_id += 1


# 2. Consultar información (todos los registros)
def list_tickets():
    print("\n========= CONSULTAR TICKETS =========")
    if not tickets:
        print("No hay tickets registrados.")
        return

    for ticket in tickets:
        ticket.show_details()


# 3. Buscar registro mediante identificador (ID)
def search_ticket_by_id():
    print("\n========= BUSCAR TICKET POR ID =========")
    if not tickets:
        print("No hay tickets registrados.")
        return

    search_id = input("Ingrese el ID del ticket a buscar: ")
    found = next((t for t in tickets if str(t.ticket_id) == search_id), None)

    if found:
        found.show_details()
    else:
        print(f"No se encontró ningún ticket con el ID #{search_id}.")