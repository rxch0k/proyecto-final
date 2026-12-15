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

        try:
            with open(self.filename, mode="r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)
                next(reader, None)
                for row in reader:
                    if row:
                        t_id = int(row[0])
                        notes = row[5] if len(row) > 5 else ""
                        ticket = Ticket(t_id, row[1], row[2], row[3], row[4], notes)
                        self.tickets.append(ticket)
                        if t_id >= self.next_id:
                            self.next_id = t_id + 1
        except Exception as e:
            print(f"Error al cargar el archivo CSV: {e}")

    def save_tickets(self):
        try:
            with open(self.filename, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["ID", "Nombre", "Asunto", "Prioridad", "Estado", "Anotaciones"])
                for t in self.tickets:
                    writer.writerow([t.ticket_id, t.name, t.subject, t.priority, t.status, t.notes])
        except Exception as e:
            print(f"Error al guardar en el archivo CSV: {e}")

    def find_by_id(self, search_id):
        try:
            target_id = int(search_id)
            for t in self.tickets:
                if t.ticket_id == target_id and t.status != "Eliminado":
                    return t
        except ValueError:
            pass
        return None

    def _clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    # OPCIÓN 1: REGISTRAR TICKET
    def add_ticket(self):
        try:
            print("\n========= REGISTRAR TICKET =========")
            name = input("Nombre de la solicitud: ").strip()
            while not name:
                print("El nombre no puede estar vacío.\n")
                name = input("Nombre de la solicitud: ").strip()

            subject = input("Asunto del ticket: ").strip()
            while not subject:
                print("El asunto no puede estar vacío.\n")
                subject = input("Asunto del ticket: ").strip()

            print("\nSeleccione la prioridad:")
            print("1. Urgente")
            print("2. Importante y urgente")
            print("3. Importante y no urgente")
            print("4. No importante y urgente")
            print("5. No importante y no urgente")

            priorities = {
                "1": "Urgente",
                "2": "Importante y urgente",
                "3": "Importante y no urgente",
                "4": "No importante y urgente",
                "5": "No importante y no urgente"
            }

            prio_opt = input("Opción de prioridad (1-5): ").strip()
            while prio_opt not in priorities:
                print("Opción inválida. Elija un número del 1 al 5.")
                prio_opt = input("Opción de prioridad (1-5): ").strip()

            priority = priorities[prio_opt]

            new_ticket = Ticket(self.next_id, name, subject, priority)
            self.tickets.append(new_ticket)
            self.save_tickets()

            print(f"\nTicket registrado con éxito bajo el ID #{self.next_id}.")
            self.next_id += 1
        except Exception as e:
            print(f"\nOcurrió un error al registrar el ticket: {e}")

    # OPCIÓN 2: ELIMINAR TICKET (Borrado lógico para permitir recuperación)
    def delete_ticket(self):
        try:
            print("\n========= ELIMINAR TICKET =========")
            active_tickets = [t for t in self.tickets if t.status != "Eliminado"]
            if not active_tickets:
                print("No hay tickets activos registrados.")
                return

            search_id = input("Ingrese el ID del ticket a eliminar: ").strip()
            found = self.find_by_id(search_id)

            if found:
                found.status = "Eliminado"
                self.save_tickets()
                print(f"\nTicket #{search_id} movido a la papelera de eliminados.")
            else:
                print(f"No se encontró ningún ticket activo con el ID '{search_id}'.")
        except Exception as e:
            print(f"\nOcurrió un error al eliminar el ticket: {e}")

    # MÉTODOS AUXILIARES DE VISUALIZACIÓN Y RECUPERACIÓN
    def _explore_category(self, target_status, title, mark_as_seen=False):
        while True:
            try:
                self._clear()
                filtered = [t for t in self.tickets if t.status == target_status]

                print(f"\n--- {title.upper()} ---")
                if not filtered:
                    print("No hay tickets en esta categoría.")
                    input("\nPresione Enter para continuar...")
                    return "sub"

                for t in filtered:
                    print(f"[ID: {t.ticket_id}] - {t.name}")

                print("\n0. Volver al menú de visualización")
                choice = input("Ingrese el ID del ticket que desea ver: ").strip()

                if choice == "0":
                    return "sub"

                choice_id = int(choice)
                selected = next((t for t in filtered if t.ticket_id == choice_id), None)

                if selected:
                    self._clear()
                    if mark_as_seen and selected.status == "Sin Revisar":
                        selected.status = "Abierto"
                        self.save_tickets()

                    selected.show_details()

                    print("\n¿Qué desea hacer ahora?")
                    print(f"1. Ver otro ticket de '{title}'")
                    print("2. Regresar al menú de visualización")
                    print("3. Regresar al menú principal")

                    nav = input("Seleccione una opción: ").strip()
                    if nav == "1":
                        continue
                    elif nav == "3":
                        return "main"
                    else:
                        return "sub"
                else:
                    print("ID no encontrado en esta lista. Intente nuevamente.")
                    input("\nPresione Enter para continuar...")
            except ValueError:
                print("Error: Debe ingresar un número de ID válido.")
                input("\nPresione Enter para continuar...")
            except Exception as e:
                print(f"Error inesperado: {e}")
                input("\nPresione Enter para continuar...")

    def _explore_deleted_tickets(self):
        while True:
            try:
                self._clear()
                deleted_list = [t for t in self.tickets if t.status == "Eliminado"]

                print("\n--- TICKETS ELIMINADOS ---")
                if not deleted_list:
                    print("No hay tickets eliminados en la papelera.")
                    input("\nPresione Enter para continuar...")
                    return "sub"

                for t in deleted_list:
                    print(f"[ID: {t.ticket_id}] - {t.name} (Asunto: {t.subject})")

                print("\n¿Qué desea hacer?")
                print("1. Recuperar un ticket")
                print("2. Regresar al menú de visualización")
                print("3. Regresar al menú principal")

                action_opt = input("\nSeleccione una opción: ").strip()

                if action_opt == "1":
                    rec_id = int(input("Ingrese el ID del ticket que desea recuperar: ").strip())
                    selected = next((t for t in deleted_list if t.ticket_id == rec_id), None)

                    if selected:
                        selected.status = "Sin Revisar"
                        self.save_tickets()
                        print(f"\n¡Ticket #{rec_id} recuperado con éxito! Ahora está en 'Tickets nuevos (Sin Revisar)'.")
                        input("\nPresione Enter para continuar...")
                    else:
                        print("ID no encontrado en la lista de eliminados.")
                        input("\nPresione Enter para continuar...")
                elif action_opt == "2":
                    return "sub"
                elif action_opt == "3":
                    return "main"
                else:
                    print("Opción inválida. Elija 1, 2 o 3.")
                    input("\nPresione Enter para continuar...")
            except ValueError:
                print("Error: Debe ingresar un valor numérico válido.")
                input("\nPresione Enter para continuar...")
            except Exception as e:
                print(f"Error inesperado: {e}")
                input("\nPresione Enter para continuar...")

    # OPCIÓN 3: VISUALIZAR TICKETS
    def list_tickets(self):
        while True:
            try:
                self._clear()
                print("\n========= VISUALIZAR TICKETS =========")
                print("1. Tickets nuevos (Sin Revisar)")
                print("2. Tickets ya vistos (Abiertos)")
                print("3. Tickets en proceso")
                print("4. Tickets ya resueltos (Cerrados)")
                print("5. Tickets eliminados")
                print("6. Regresar al menú principal")

                opt = input("\nSeleccione una categoría: ").strip()

                if opt == "1":
                    action = self._explore_category("Sin Revisar", "Tickets Nuevos", mark_as_seen=True)
                elif opt == "2":
                    action = self._explore_category("Abierto", "Tickets Ya Vistos", mark_as_seen=False)
                elif opt == "3":
                    action = self._explore_category("En proceso", "Tickets En Proceso", mark_as_seen=False)
                elif opt == "4":
                    action = self._explore_category("Cerrado", "Tickets Ya Resueltos", mark_as_seen=False)
                elif opt == "5":
                    action = self._explore_deleted_tickets()
                elif opt == "6":
                    break
                else:
                    print("Opción inválida. Intente nuevamente.")
                    input("\nPresione Enter para continuar...")
                    continue

                if action == "main":
                    break
            except Exception as e:
                print(f"Error en el menú de visualización: {e}")
                input("\nPresione Enter para continuar...")

    # OPCIÓN 4: BUSCAR TICKET POR ID
    def search_ticket_by_id(self):
        try:
            print("\n========= BUSCAR TICKET POR ID =========")
            active_tickets = [t for t in self.tickets if t.status != "Eliminado"]
            if not active_tickets:
                print("No hay tickets activos registrados.")
                return

            search_id = input("Ingrese el ID del ticket a buscar: ").strip()
            found = self.find_by_id(search_id)

            if found:
                found.show_details()
            else:
                print(f"No se encontró ningún ticket activo con el ID '{search_id}'.")
        except Exception as e:
            print(f"\nOcurrió un error al buscar el ticket: {e}")

    # OPCIÓN 5: ACTUALIZAR ESTADO Y ANOTACIONES
    def update_ticket_status(self):
        try:
            print("\n========= ACTUALIZAR ESTADO Y ANOTACIONES =========")
            active_tickets = [t for t in self.tickets if t.status != "Eliminado"]
            if not active_tickets:
                print("No hay tickets activos registrados.")
                return

            search_id = input("Ingrese el ID del ticket a actualizar: ").strip()
            found = self.find_by_id(search_id)

            if not found:
                print(f"No se encontró ningún ticket activo con el ID '{search_id}'.")
                return

            found.show_details()
            print(f"Anotaciones previas: {found.notes if found.notes else 'Sin anotaciones'}")
            print("==========================================")

            new_notes = input("\nIngrese anotaciones (presione Enter para mantener las actuales): ").strip()
            if new_notes:
                found.notes = new_notes

            print("\nSeleccione el nuevo estado:")
            print("1. Abierto")
            print("2. En proceso")
            print("3. Cerrado")

            statuses = {
                "1": "Abierto",
                "2": "En proceso",
                "3": "Cerrado"
            }

            status_opt = input("Opción de estado (1-3): ").strip()
            while status_opt not in statuses:
                print("\nOpción inválida. Elija un número del 1 al 3.")
                status_opt = input("Opción de estado (1-3): ").strip()

            found.status = statuses[status_opt]
            self.save_tickets()
            print(f"\nTicket actualizado: Estado '{found.status}' y anotaciones guardadas.")
        except Exception as e:
            print(f"\nOcurrió un error al actualizar el ticket: {e}")

    # OPCIÓN 6: RESUMEN DE TICKETS (Incluye No visualizados)
    def summary(self):
        try:
            print("\n========= RESUMEN DE TICKETS =========")
            active_tickets = [t for t in self.tickets if t.status != "Eliminado"]
            if not active_tickets:
                print("No hay tickets activos registrados.")
                return

            no_visualizados = 0
            abiertos = 0
            en_proceso = 0
            cerrados = 0

            for ticket in active_tickets:
                if ticket.status == "Sin Revisar":
                    no_visualizados += 1
                elif ticket.status == "Abierto":
                    abiertos += 1
                elif ticket.status == "En proceso":
                    en_proceso += 1
                elif ticket.status == "Cerrado":
                    cerrados += 1

            print(f"Total de tickets activos registrados: {len(active_tickets)}")
            print(f"- No visualizados (Sin Revisar): {no_visualizados}")
            print(f"- Ya vistos (Abiertos): {abiertos}")
            print(f"- En proceso: {en_proceso}")
            print(f"- Resueltos (Cerrados): {cerrados}")
        except Exception as e:
            print(f"\nOcurrió un error al generar el resumen: {e}")