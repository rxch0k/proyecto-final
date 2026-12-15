# Sistema de gestión de tickets

### Proyecto Final para Programación II, hecho por Richard Pons, Viktor Ruiz y Maricruz Rodriguez

Aplicación de consola desarrollada en Python bajo el modelo de Programación Orientada a Objetos (POO) para registrar, consultar, actualizar y gestionar solicitudes de soporte técnico con persistencia de datos en archivos CSV.

## Estructura del proyecto

El código está dividido en tres módulos principales:

* `ticket.py`: Define la clase `Ticket`, encargada de modelar cada solicitud con sus atributos (ID, nombre de solicitud, asunto, prioridad y estado) y su método para mostrar los detalles en consola.
* `gestor_tickets.py`: Define la clase `GestorTickets`, que administra la colección de tickets en memoria, ejecuta las operaciones de registro, consulta, búsqueda, actualización, eliminación y generación de resumen por estado, y gestiona la lectura y escritura del archivo CSV.
* `main.py`: Punto de entrada del programa. Controla el menú interactivo de 7 opciones en consola, valida las entradas del usuario y conecta las opciones elegidas con los métodos del gestor.
* `tickets.csv`: Archivo de almacenamiento local generado automáticamente para conservar los registros entre ejecuciones.

## Requisitos

* Python 3.6 o superior.
* No requiere instalación de librerías externas (utiliza únicamente módulos estándar como `csv` y `os`).

## Ejecución

1. Clona este repositorio (o descárgalo desde **Code > Download ZIP** y descomprímelo):

   ```bash
   git clone https://github.com/rxch0k/proyecto-final
   cd proyecto-final
   ```


2. Ejecuta el archivo principal desde la terminal.
   ```bash
   python main.py
   ```
