import threading
import time

# Shared resource - available seats
available_seats = 50

def book_ticket(passenger_name, seats_to_book):
    """
    This function simulates booking tickets WITHOUT any protection.
    Multiple threads can access available_seats at the same time.
    This causes OVERBOOKING!
    """
    global available_seats

    print(f"{passenger_name} is trying to book {seats_to_book} seats...")

    # Check if seats are available
    if available_seats >= seats_to_book:
        print(f"{passenger_name} saw {available_seats} seats available")

        # Simulating some processing time (checking payment, etc.)
        time.sleep(0.01)

        # Book the seats
        available_seats -= seats_to_book
        print(f"{passenger_name} successfully booked {seats_to_book} seats. Remaining: {available_seats}")
    else:
        print(f"{passenger_name} could not book. Not enough seats!")

def main():
    print("=" * 60)
    print("BOOKING SYSTEM WITHOUT LOCK (RACE CONDITION)")
    print("=" * 60)
    print(f"Initial available seats: {available_seats}\n")

    # Create multiple threads (passengers trying to book at the same time)
    threads = []

    # Simulating 10 passengers each trying to book 10 seats
    # Total demand = 100 seats, but we only have 50 seats
    for i in range(10):
        passenger_name = f"Passenger_{i+1}"
        thread = threading.Thread(target=book_ticket, args=(passenger_name, 10))
        threads.append(thread)

    # Start all threads at once
    for thread in threads:
        thread.start()

    # Wait for all threads to finish
    for thread in threads:
        thread.join()

    print("\n" + "=" * 60)
    print(f"Final available seats: {available_seats}")
    print("=" * 60)

    # Check if overbooking happened
    if available_seats < 0:
        print("OVERBOOKING DETECTED! This is a RACE CONDITION problem!")
        print(f"We sold {abs(available_seats)} more seats than available!")
    else:
        print("No overbooking (run again, race conditions are random)")

if __name__ == "__main__":
    main()
