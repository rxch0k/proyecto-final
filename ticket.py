class Ticket:
    def __init__(self, ticket_id, name, subject, priority, status="Sin Revisar"):
        self.ticket_id = ticket_id
        self.name = name
        self.subject = subject
        self.priority = priority
        self.status = status

    def show_details(self):
        print("\n==========================================")
        print(f"ID del Ticket: #{self.ticket_id}")
        print(f"Nombre de solicitud: {self.name}")
        print(f"Asunto: {self.subject}")
        print(f"Prioridad: {self.priority}")
        print(f"Estado: {self.status}")
        print("==========================================")
