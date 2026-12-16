import random
import string


def generate_random_number():
  try:
    low = int(input("Enter minimum value: "))
    high = int(input("Enter maximum value: "))
    print(f"Generated Random Number: {random.randint(low, high)}")
  except ValueError:
    print("Please enter valid integers.")


def generate_random_list():
  try:
    count = int(input("How many random numbers in the list? "))
    low = int(input("Enter minimum value: "))
    high = int(input("Enter maximum value: "))
    rand_list = [random.randint(low, high) for _ in range(count)]
    print(f"Generated List: {rand_list}") 
    if count >= 2:
      sample_size = min(2, count)
      print(f"Random Sample (2 items): {random.sample(rand_list, sample_size)}")
  except ValueError:
    print("Please enter valid integers.")


def create_random_password():
  try:
    length = int(input("Enter password length: "))
    if length < 4:
      print("Password length should be at least 4.")
      return
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = "".join(random.choice(chars) for _ in range(length))
    print(f"Generated Password: {password}")
  except ValueError:
    print("Please enter a valid integer.")


def generate_random_otp():
  otp = random.randint(100000, 999999)
  print(f"Generated 6-Digit OTP: {otp}")


def game_simulation():
  coin = random.choice(["Heads", "Tails"])
  dice = random.randint(1, 6)
  print(f"Coin Toss Result: {coin} | Dice Roll Result: {dice}")


def menu():
  while True:
    print("\n============================")
    print("Random Data Generation:")
    print("1. Generate Random Number")
    print("2. Generate Random List & Sample")
    print("3. Create Random Password")
    print("4. Generate Random OTP")
    print("5. Game Simulation (Coin & Dice)")
    print("6. Back to Main Menu")
    choice = input("Enter your choice: ")

    if choice == "1":
      generate_random_number()
    elif choice == "2":
      generate_random_list()
    elif choice == "3":
      create_random_password()
    elif choice == "4":
      generate_random_otp()
    elif choice == "5":
      game_simulation()
    elif choice == "6":
      break
    else:
      print("Invalid choice. Please try again.")


if __name__ == "__main__":
  menu()
