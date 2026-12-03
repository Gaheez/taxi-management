import sqlite3


def add_driver(connection):
    full_name = input("Full name: ").strip()
    license_number = input("License Number: ").strip()
    phone_number = input("Phone Number: ").strip()
    status = input("Status (active/inactive): ").strip().lower()

    if not full_name or not license_number or not phone_number:
        print("All driver fields must be filled in.")
        return

    if status not in ("active", "inactive"):
        print("Invalid status. Use 'active' or 'inactive'.")
        return #beendet add driver
    
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO drivers (full_name, license_number, phone_number,"
            " status) VALUES (?, ?, ?, ?)", 
            (full_name, license_number, phone_number, status)
        ) 

        connection.commit()
        print("Driver added successfully.")

    except sqlite3.IntegrityError:
        connection.rollback()
        print("Could not add driver. The license number may already be taken.")



def list_drivers(connection):
    cursor = connection.cursor() # entgegennehmer
    cursor.execute("SELECT * FROM drivers") #befehl ausführen

    drivers = cursor.fetchall() #ergebnis speichern

    for driver in drivers:
        print(f"ID: {driver[0]} | Name: {driver[1]} | Status: {driver[4]}")
