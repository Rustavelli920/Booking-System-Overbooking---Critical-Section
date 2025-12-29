# Booking System Overbooking

This is a simple project that shows why overbooking can happen in booking systems and how to prevent it.

## What is this project about?

This project is based on a real case where **Centrum Air** airline sold more tickets than available seats. Two passengers were left at Istanbul airport because the airline overbooked the flight.

I created a simple booking system in Python to show:

1. How overbooking happens (race condition)
2. How to prevent it (using locks)

## Project Structure

```
Booking System Overbooking/
├── backend/
│   ├── SaveBooking.py    # Shows the solution
│   └── UnSaveBooking.py  # Shows the solution# Shows overbooking problem
├── README.md             
└── report.docx           # Explanation document
```

## What each file does

### backend/UnSaveBooking.py

This file shows the **problem**. It simulates multiple passengers trying to book tickets at the same time without any protection. Because multiple threads access the same variable (available_seats) at once, overbooking happens.

**What happens:**

- 10 passengers try to book 10 seats each (100 seats total)
- But we only have 50 seats available
- Without lock protection, the system sells more than 50 seats
- This is called a **race condition**

### backend/SaveBooking.py

This file shows the **solution**. It uses `threading.Lock()` to protect the critical section. Only one thread can access the booking logic at a time.

**What happens:**

- Same scenario: 10 passengers try to book 10 seats each
- But now we use a lock to protect the critical section
- Only one passenger can check and book seats at a time
- After 50 seats are sold, other passengers are properly rejected
- No overbooking!

## How to run the code

You need Python 3 installed on your computer.

### Step 1: Run the version UnSaveBooking(shows the problem)

```bash
cd backend
python3 UnSaveBooking.py
```

You will see overbooking happen. The final available seats will be negative (like -10 or -20), which means we sold more seats than we had.

### Step 2: Run the version SaveBooking (shows the solution)

```bash
python3 SaveBooking.py
```

You will see that only 5 passengers get their tickets (5 × 10 = 50 seats), and the rest are properly rejected. No overbooking!

## Why does overbooking happen?

When multiple threads (passengers) try to book tickets at the same time:

1. Thread A checks: "50 seats available? Yes, I can book 10"
2. Thread B checks: "50 seats available? Yes, I can book 10" (at the same time!)
3. Thread A books 10 seats → 40 remaining
4. Thread B books 10 seats → 30 remaining

But if both checked at the same time when there were 50 seats, both think they can book. This is the **race condition**.

## How does lock solve it?

A lock makes threads wait in line. Only one thread can enter the critical section at a time:

1. Thread A acquires lock → checks and books → releases lock
2. Thread B waits... waits... now acquires lock → checks and books → releases lock

This way, they don't interfere with each other.

## Concepts demonstrated

- **Critical Section**: The part of code where shared resources are accessed
- **Race Condition**: When multiple threads access shared data simultaneously
- **Mutual Exclusion**: Using locks to ensure only one thread accesses critical section
- **Synchronization**: Coordinating threads to prevent conflicts

## Requirements

- Python 3.x
- No external libraries needed (uses built-in `threading` module)

## 
