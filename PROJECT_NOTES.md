# Taxi Management System – Project Notes

## Use Cases

1. As a dispatcher, I want to register new drivers and view existing drivers so that I can manage driver records.
2. As a dispatcher, I want to register vehicles and view existing vehicles so that I can manage the taxi fleet.
3. As a dispatcher, I want to start and end shifts with assigned drivers and vehicles so that every assignment can be tracked.
4. As a dispatcher, I want to record trips during an active shift so that the route, time, and fare are saved.
5. As a dispatcher, I want to view daily revenue and trip counts so that I can evaluate business performance.

## Business Rules

1. A driver can have only one active shift at a time.
2. A vehicle can have only one active shift at a time.
3. A trip can only be recorded during an active shift.
4. The fare for a completed trip must be greater than zero.
5. A shift must end after it starts.
6. Only active drivers and vehicles can be assigned to new shifts.
7. Trips within the same shift must not overlap.
8. A trip must end after it starts.
9. Vehicle license plates must be unique regardless of letter case.
10. A completed trip cannot end in the future.

## Data Structure

### `drivers`

- `id`: Unique driver ID
- `full_name`: Full name of the driver
- `license_number`: Driver's license number
- `phone_number`: Driver's phone number
- `status`: Current driver status (`active`, `inactive`)

### `vehicles`

- `id`: Unique vehicle ID
- `license_plate`: Unique license plate of the vehicle
- `brand`: Brand of the vehicle
- `model`: Model of the vehicle
- `status`: Current vehicle status (`active`, `maintenance`, `inactive`)

### `shifts`

- `id`: Unique shift ID
- `driver_id`: ID of the assigned driver
- `vehicle_id`: ID of the assigned vehicle
- `started_at`: Date and time when the shift starts
- `ended_at`: Date and time when the shift ends (`NULL` while the shift is active)

### `trips`

- `id`: Unique trip ID
- `shift_id`: ID of the associated shift
- `pickup_location`: Location where the trip starts
- `dropoff_location`: Location where the trip ends
- `started_at`: Date and time when the trip starts
- `ended_at`: Date and time when the trip ends
- `fare_cents`: Fare stored as integer cents

## Database Relationships

- One driver can have many shifts (1:N).
- One vehicle can have many shifts (1:N).
- Each shift belongs to exactly one driver and one vehicle.
- One shift can have many trips (1:N).
- Each trip belongs to exactly one shift.

## Technical Decisions

- **Python:** Used for application logic and terminal interaction.
- **SQLite:** Used for persistent relational data storage.
- **Modular architecture:** Application logic is organized into separate Python files based on responsibilities.
- **Parameterized SQL queries:** Used to prevent SQL injection through user input.
- **Integer-based monetary storage:** Fares are stored in cents using `fare_cents` to avoid floating-point inaccuracies during storage.
- **UTC timestamps:** All timestamps use a consistent time standard.
- **Database constraints and indexes:** Used to enforce data integrity through `PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL`, `UNIQUE`, `CHECK`, and `UNIQUE INDEX`.
- **Exception handling:** Used to handle invalid inputs and selected database errors through `try` and `except`.

---

# Deutsche Version – Projektnotizen

## Anwendungsfälle (Use Cases)

1. Als Disponent möchte ich neue Fahrer registrieren und vorhandene Fahrer anzeigen, damit ich die Fahrerdaten verwalten kann.
2. Als Disponent möchte ich Fahrzeuge registrieren und vorhandene Fahrzeuge anzeigen, damit ich die Taxiflotte verwalten kann.
3. Als Disponent möchte ich Schichten mit zugewiesenen Fahrern und Fahrzeugen starten und beenden, damit jede Zuweisung nachvollziehbar ist.
4. Als Disponent möchte ich Fahrten während einer aktiven Schicht erfassen, damit Strecke, Fahrtzeit und Fahrpreis gespeichert werden.
5. Als Disponent möchte ich den Tagesumsatz und die Anzahl der Fahrten anzeigen, damit ich die wirtschaftliche Leistung beurteilen kann.

## Geschäftsregeln (Business Rules)

1. Ein Fahrer darf gleichzeitig nur eine aktive Schicht haben.
2. Ein Fahrzeug darf gleichzeitig nur einer aktiven Schicht zugewiesen sein.
3. Eine Fahrt darf nur während einer aktiven Schicht erfasst werden.
4. Der Fahrpreis einer abgeschlossenen Fahrt muss größer als null sein.
5. Eine Schicht muss nach ihrem Beginn enden.
6. Nur aktive Fahrer und Fahrzeuge dürfen einer neuen Schicht zugewiesen werden.
7. Fahrten innerhalb derselben Schicht dürfen sich zeitlich nicht überschneiden.
8. Eine Fahrt muss nach ihrem Beginn enden.
9. Fahrzeugkennzeichen müssen unabhängig von Groß- und Kleinschreibung eindeutig sein.
10. Das Ende einer abgeschlossenen Fahrt darf nicht in der Zukunft liegen.

## Datenstruktur (Data Structure)

### `drivers`

- `id`: Eindeutige Fahrer-ID
- `full_name`: Vollständiger Name des Fahrers
- `license_number`: Führerscheinnummer des Fahrers
- `phone_number`: Telefonnummer des Fahrers
- `status`: Aktueller Fahrerstatus (`active`, `inactive`)

### `vehicles`

- `id`: Eindeutige Fahrzeug-ID
- `license_plate`: Eindeutiges Fahrzeugkennzeichen
- `brand`: Marke des Fahrzeugs
- `model`: Modell des Fahrzeugs
- `status`: Aktueller Fahrzeugstatus (`active`, `maintenance`, `inactive`)

### `shifts`

- `id`: Eindeutige Schicht-ID
- `driver_id`: ID des zugewiesenen Fahrers
- `vehicle_id`: ID des zugewiesenen Fahrzeugs
- `started_at`: Datum und Uhrzeit des Schichtbeginns
- `ended_at`: Datum und Uhrzeit des Schichtendes (`NULL`, solange die Schicht aktiv ist)

### `trips`

- `id`: Eindeutige Fahrt-ID
- `shift_id`: ID der zugehörigen Schicht
- `pickup_location`: Abholort der Fahrt
- `dropoff_location`: Zielort der Fahrt
- `started_at`: Datum und Uhrzeit des Fahrtbeginns
- `ended_at`: Datum und Uhrzeit des Fahrtendes
- `fare_cents`: Fahrpreis, gespeichert als ganzzahliger Centbetrag

## Datenbankbeziehungen (Database Relationships)

- Ein Fahrer kann mehrere Schichten haben (1:N).
- Ein Fahrzeug kann mehreren Schichten zugeordnet sein (1:N).
- Jede Schicht gehört zu genau einem Fahrer und einem Fahrzeug.
- Eine Schicht kann mehrere Fahrten enthalten (1:N).
- Jede Fahrt gehört zu genau einer Schicht.

## Technische Entscheidungen (Technical Decisions)

- **Python:** Wird für die Anwendungslogik und die Interaktion über das Terminal verwendet.
- **SQLite:** Wird für die dauerhafte relationale Datenspeicherung verwendet.
- **Modulare Architektur:** Die Anwendungslogik wird entsprechend ihrer Verantwortlichkeiten auf separate Python-Dateien aufgeteilt.
- **Parameterisierte SQL-Abfragen:** Werden verwendet, um SQL-Injection durch Benutzereingaben zu verhindern.
- **Ganzzahlige Speicherung von Geldbeträgen:** Fahrpreise werden mithilfe von `fare_cents` in Cent gespeichert, um Rundungsungenauigkeiten bei der Speicherung zu vermeiden.
- **UTC-Zeitstempel:** Alle Zeitstempel verwenden einen einheitlichen Zeitstandard.
- **Datenbankbedingungen und Indizes:** Werden verwendet, um die Datenintegrität durch `PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL`, `UNIQUE`, `CHECK` und `UNIQUE INDEX` sicherzustellen.
- **Fehlerbehandlung:** Ungültige Eingaben und ausgewählte Datenbankfehler werden mithilfe von `try` und `except` abgefangen.