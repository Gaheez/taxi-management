import sqlite3


def start_shift(connection):
    try:
        driver_id = int(input("Driver ID: "))
        vehicle_id = int(input("Vehicle ID: "))

    except ValueError:
        print("Driver ID and vehicle ID must be whole numbers.")
        return

    cursor = connection.cursor()

    cursor.execute( #fahrer
        "SELECT full_name FROM drivers WHERE id = ? AND status = 'active'"
        , (driver_id,)#immer als tupel oder liste ersetzt die ?
    )

    driver = cursor.fetchone()

    if driver is None: #suche
        print("Active driver not found.")
        return

    cursor.execute( #vehicle
        "SELECT license_plate FROM vehicles WHERE id = ? AND status = 'active'"
        , (vehicle_id,)
    )

    vehicle = cursor.fetchone()

    if vehicle is None: #suche
        print("Active vehicle not found")
        return

    #fahrer laufende schicht?
    cursor.execute( 
        "SELECT id FROM shifts WHERE driver_id = ? AND ended_at IS NULL",
        (driver_id,)
    )

    active_driver_shift = cursor.fetchone()

    if active_driver_shift is not None:
        print("Driver already has an active shift.")
        return

    #fahrzeug laufende schicht?
    cursor.execute(
        "SELECT id FROM shifts WHERE vehicle_id = ? AND ended_at IS NULL", 
        (vehicle_id,)
    )

    active_vehicle_shift = cursor.fetchone()

    if active_vehicle_shift is not None:
        print("Vehicle already has an active shift.")
        return


    try:
        cursor.execute(
        "INSERT INTO shifts (driver_id, vehicle_id, started_at) "
        "VALUES (?, ?, CURRENT_TIMESTAMP)",
        (driver_id, vehicle_id)
        )

        connection.commit()
        print("Shift started successfully.")

    except sqlite3.Error:
        connection.rollback()
        print("Could not start shift.")



def end_shift(connection):
    try:
        shift_id = int(input("Shift ID: "))

    except ValueError:
        print("Shift ID must be a whole number.")
        return

    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, ended_at FROM shifts WHERE id = ?",
        (shift_id,)
    )

    shift = cursor.fetchone()

    if shift is None:
        print("Shift not found.")
        return

    if shift[1] is not None:
        print("Shift has already ended.")
        return


    try:
        cursor.execute(
            "UPDATE shifts SET ended_at = CURRENT_TIMESTAMP WHERE id = ?",
            (shift_id,)
        )

        connection.commit()
        print("Shift ended successfully.")

    except sqlite3.Error:
        connection.rollback()
        print("Could not end shift.")



def list_shifts(connection):
    cursor = connection.cursor()

    cursor.execute(
        "SELECT shifts.id, drivers.full_name, vehicles.license_plate, shifts.started_at, shifts.ended_at "
        "FROM shifts "
        "JOIN drivers ON shifts.driver_id = drivers.id "
        "JOIN vehicles ON shifts.vehicle_id = vehicles.id"
    )

    shifts = cursor.fetchall()

    for shift in shifts:
        print(f"ID: {shift[0]} | Driver: {shift[1]} | Vehicle: {shift[2]} | "
        f"Start: {shift[3]} | End: {shift[4]}")