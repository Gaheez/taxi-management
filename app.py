from database import get_connection
from drivers import add_driver, list_drivers
from vehicles import add_vehicle, list_vehicles
from shifts import start_shift, end_shift, list_shifts
from trips import add_trip, list_trips, daily_revenue



def main():
    
    connection = get_connection()

    print("Database connection successful.")

    while True:
        print("\nTaxi Management System")
        print("1. List drivers")
        print("2. Add driver")
        print("3. List vehicles")
        print("4. Add vehicle")
        print("5. Start shift")
        print("6. List shifts")
        print("7. End shift")
        print("8. Add trip")
        print("9. List trips")
        print("10. Daily revenue")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            list_drivers(connection)
        elif choice == "2":
            add_driver(connection)
        elif choice == "3":
            list_vehicles(connection)
        elif choice == "4":
            add_vehicle(connection)
        elif choice == "5":
            start_shift(connection)
        elif choice == "6":
            list_shifts(connection)
        elif choice == "7":
            end_shift(connection)
        elif choice == "8":
            add_trip(connection)
        elif choice == "9":
            list_trips(connection)
        elif choice == "10":
            daily_revenue(connection)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

    connection.close()
#main guard
if __name__ == "__main__":
    main()
