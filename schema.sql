CREATE TABLE IF NOT EXISTS drivers (
    id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    license_number TEXT NOT NULL UNIQUE,
    phone_number TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('active', 'inactive'))
);

CREATE TABLE IF NOT EXISTS vehicles (
    id INTEGER PRIMARY KEY,
    license_plate TEXT NOT NULL UNIQUE,
    brand TEXT NOT NULL,
    model TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('active', 'maintenance', 'inactive'))
);

CREATE TABLE IF NOT EXISTS shifts (
    id INTEGER PRIMARY KEY,
    driver_id INTEGER NOT NULL,
    vehicle_id INTEGER NOT NULL,
    started_at TEXT NOT NULL,
    ended_at TEXT,
    FOREIGN KEY (driver_id) REFERENCES drivers(id),
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id)
);

CREATE TABLE IF NOT EXISTS trips (
    id INTEGER PRIMARY KEY,
    shift_id INTEGER NOT NULL,
    pickup_location TEXT NOT NULL,
    dropoff_location TEXT NOT NULL,
    started_at TEXT NOT NULL,
    ended_at TEXT NOT NULL,
    fare_cents INTEGER NOT NULL CHECK (fare_cents > 0),
    FOREIGN KEY (shift_id) REFERENCES shifts(id)
);

CREATE UNIQUE INDEX IF NOT EXISTS unique_active_driver_shift
ON shifts(driver_id)
WHERE ended_at IS NULL;

CREATE UNIQUE INDEX IF NOT EXISTS unique_active_vehicle_shift
ON shifts(vehicle_id)
WHERE ended_at IS NULL;

CREATE UNIQUE INDEX IF NOT EXISTS unique_license_plate_nocase
ON vehicles(license_plate COLLATE NOCASE);


