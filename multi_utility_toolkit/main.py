from toolkit import (
    datetime_utils,
    explorer_utils,
    file_utils,
    math_utils,
    random_utils,
    uuid_utils,
)


def main():
  while True:
    print("\n============================")
    print("Welcome to Multi-Utility Toolkit")
    print("============================")
    print("Choose an option:")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operations (Custom Module)")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")
    print("============================")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
      datetime_utils.menu()
    elif choice == "2":
      math_utils.menu()
    elif choice == "3":
      random_utils.menu()
    elif choice == "4":
      uuid_utils.generate_uuid()
    elif choice == "5":
      file_utils.menu()
    elif choice == "6":
      explorer_utils.explore_module()
    elif choice == "7":
      print("\n============================")
      print("Thank you for using the Multi-Utility Toolkit!")
      print("============================")
      break
    else:
      print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
  main()
