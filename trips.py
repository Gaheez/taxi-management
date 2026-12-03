import sqlite3
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation


def add_trip(connection):
    try:
        shift_id = int(input("Shift ID: "))

    except ValueError:
        print("Shift ID must be a whole number.")
        return

    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, ended_at, started_at FROM shifts WHERE id = ?",
        (shift_id,)
    )

    shift = cursor.fetchone()

    if shift is None:
        print("Shift not found.")
        return

    if shift[1] is not None:
        print("Cannot add a trip to an ended shift.")
        return

    pickup_location = input("Pickup location: ").strip()
    dropoff_location = input("Dropoff location: ").strip()

    if not pickup_location or not dropoff_location:
        print("Pickup and dropoff locations must not be empty.")
        return
    
#fahrtbeginn und fahrtende
    try:
        started_at = datetime.strptime(
            input("Trip start (YYYY-MM-DD HH:MM UTC): "),
            "%Y-%m-%d %H:%M"
        )

        ended_at = datetime.strptime(
            input("Trip end (YYYY-MM-DD HH:MM UTC): "),
            "%Y-%m-%d %H:%M"
        )

    except ValueError:
        print("Invalid date or time format.")
        return

#prüfung der zeit
    if ended_at <= started_at: #fahrt muss nach beginn enden
        print("Trip must end after it starts.")
        return

    shift_start = datetime.fromisoformat(shift[2])

    if started_at < shift_start.replace(second=0, microsecond=0): 
        print("Trip cannot start before the shift.")
        return

    if ended_at > datetime.now(timezone.utc).replace(tzinfo=None):
        print("Trip cannot end in the future.")
        return

    cursor.execute(
        "SELECT id FROM trips WHERE shift_id = ? "
        "AND started_at < ? AND ended_at > ?",
        (
            shift_id,
            ended_at.isoformat(sep=" "),
            started_at.isoformat(sep=" ")
        )
    )

    overlapping_trip = cursor.fetchone()

    if overlapping_trip is not None:
        print("Trip overlaps with an existing trip.")
        return

# Fare validation
    try:
        fare = Decimal(input("Fare in EUR: ").replace(",", "."))

        if not fare.is_finite() or fare <= 0:
            print("Fare must be greater than zero.")
            return

        if fare.as_tuple().exponent < -2:
            print("Fare must have a maximum of two decimal places.")
            return

        if fare > Decimal("92233720368547758.07"):
            print("Fare is too large.")
            return

        fare_cents = int(fare * 100)

    except InvalidOperation:
        print("Fare must be a valid number.")
        return

# Save trip
    try:
        cursor.execute(
            "INSERT INTO trips "
            "(shift_id, pickup_location, dropoff_location, "
            "started_at, ended_at, fare_cents) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (
                shift_id, pickup_location, dropoff_location,
                started_at.isoformat(sep=" "),
                ended_at.isoformat(sep=" "),
                fare_cents
            )
        )

        connection.commit()
        print("Trip added successfully.")

    except sqlite3.IntegrityError:
        connection.rollback()
        print("Could not add trip.")



def list_trips(connection):
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, shift_id, pickup_location, dropoff_location, "
        "started_at, ended_at, fare_cents FROM trips"
    )

    trips = cursor.fetchall()

    for trip in trips:
        print(
            f"ID: {trip[0]} | Shift: {trip[1]} | From: {trip[2]} | To: {trip[3]} | "
            f"Start: {trip[4]} | End: {trip[5]} | Fare: {trip[6] / 100:.2f} EUR"
        )



def daily_revenue(connection):
    try:
        selected_date = datetime.strptime(
            input("Date (YYYY-MM-DD): "),
            "%Y-%m-%d"
        ).date().isoformat()

    except ValueError:
        print("Invalid date format.")
        return

    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*), COALESCE(SUM(fare_cents), 0) "
        "FROM trips WHERE DATE(ended_at) = ?",
        (selected_date,)
    )

    revenue = cursor.fetchone()

    print(f"Date: {selected_date}")
    print(f"Total trips: {revenue[0]}")
    print(f"Total revenue: {revenue[1] / 100:.2f} EUR")