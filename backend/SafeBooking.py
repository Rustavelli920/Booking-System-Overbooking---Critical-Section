import threading
import time

# Shared resource - available seats
available_seats = 50

# Create a lock to protect the critical section
lock = threading.Lock()

def book_ticket(passenger_name, seats_to_book):
    """
    This function simulates booking tickets WITH lock protection.
    Only one thread can access the critical section at a time.
    This PREVENTS overbooking!
    """
    global available_seats

    print(f"{passenger_name} is trying to book {seats_to_book} seats...")

    # CRITICAL SECTION starts here - only one thread can enter
    lock.acquire()
    try:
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
    finally:
        # Always release the lock, even if an error happens
        lock.release()
        # CRITICAL SECTION ends here

def main():
    print("=" * 60)
    print("BOOKING SYSTEM WITH LOCK (PROTECTED)")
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

    # Check result
    if available_seats < 0:
        print("OVERBOOKING DETECTED! (This should not happen with lock)")
    else:
        print("No overbooking! Lock successfully prevented race condition.")
        print(f"First 5 passengers got seats, last 5 were rejected properly.")

if __name__ == "__main__":
    main()
