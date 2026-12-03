import sqlite3


def add_vehicle(connection):
    license_plate = input("Plate: ").strip().upper()
    brand = input("Brand: ").strip()
    model = input("Model: ").strip()
    status = input("Status: ").strip().lower()

    if not license_plate or not brand or not model:
        print("All vehicle fields must be filled in.")
        return
    
    if status not in ("active", "maintenance", "inactive"):
        print("Invalid status. Use 'active', 'maintenance' or 'inactive'.")
        return

    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO vehicles (license_plate, brand, model, status) "
            "VALUES (?, ?, ?, ?)",
            (license_plate, brand, model, status)
        )

        connection.commit()
        print("Added vehicle successfully.")

    except sqlite3.IntegrityError:
        connection.rollback()
        print("Could not add vehicle. The license plate may already be taken.")



def list_vehicles(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM vehicles")

    vehicles = cursor.fetchall()

    for vehicle in vehicles:
        print(f"ID: {vehicle[0]} | Plate: {vehicle[1]} | Brand: {vehicle[2]}" 
        f" | Model: {vehicle[3]} | Status: {vehicle[4]}")
