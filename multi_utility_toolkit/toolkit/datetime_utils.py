from datetime import datetime
import time


def display_current_datetime():
  now = datetime.now()
  print(f"\nCurrent Date and Time: {now.strftime('%Y-%m-%d %H:%M:%S')}")


def calculate_date_difference():
  try:
    d1_str = input("Enter the first date (YYYY-MM-DD): ")
    d2_str = input("Enter the second date (YYYY-MM-DD): ")
    d1 = datetime.strptime(d1_str, "%Y-%m-%d")
    d2 = datetime.strptime(d2_str, "%Y-%m-%d")
    diff = abs((d2 - d1).days)
    print(f"Difference: {diff} days")
  except ValueError:
    print("Invalid date format! Please use YYYY-MM-DD.")


def format_custom_date():
  try:
    d_str = input("Enter date (YYYY-MM-DD): ")
    dt = datetime.strptime(d_str, "%Y-%m-%d")
    print("Choose format:")
    print("1. DD/MM/YYYY")
    print("2. Month DD, YYYY (e.g., January 04, 2025)")
    print("3. Day of Week, DD Mon YYYY")
    fmt_choice = input("Enter format choice (1-3): ")

    if fmt_choice == "1":
      print(f"Formatted Date: {dt.strftime('%d/%m/%Y')}")
    elif fmt_choice == "2":
      print(f"Formatted Date: {dt.strftime('%B %d, %Y')}")
    elif fmt_choice == "3":
      print(f"Formatted Date: {dt.strftime('%A, %d %b %Y')}")
    else:
      print("Invalid format choice.")
  except ValueError:
    print("Invalid date format! Please use YYYY-MM-DD.")


def stopwatch():
  input("Press ENTER to start the stopwatch...")
  start_time = time.time()
  input("Stopwatch running... Press ENTER to stop.")
  elapsed = time.time() - start_time
  print(f"Elapsed Time: {elapsed:.2f} seconds")


def countdown_timer():
  try:
    seconds = int(input("Enter countdown time in seconds: "))
    while seconds > 0:
      print(f"Time remaining: {seconds}s", end="\r")
      time.sleep(1)
      seconds -= 1
    print("\nTime's up!")
  except ValueError:
    print("Please enter a valid integer.")


def menu():
  while True:
    print("\n============================")
    print("Datetime and Time Operations:")
    print("1. Display current date and time")
    print("2. Calculate difference between two dates/times")
    print("3. Format date into custom format")
    print("4. Stopwatch")
    print("5. Countdown Timer")
    print("6. Back to Main Menu")
    choice = input("Enter your choice: ")

    if choice == "1":
      display_current_datetime()
    elif choice == "2":
      calculate_date_difference()
    elif choice == "3":
      format_custom_date()
    elif choice == "4":
      stopwatch()
    elif choice == "5":
      countdown_timer()
    elif choice == "6":
      break
    else:
      print("Invalid choice. Please try again.")


if __name__ == "__main__":
  menu()
