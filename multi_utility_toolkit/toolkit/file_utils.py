import os


def create_file():
  filename = input("Enter file name: ")
  try:
    with open(filename, "w") as f:
      pass
    print("File created successfully!")
  except OSError as e:
    print(f"Error creating file: {e}")


def write_file():
  filename = input("Enter file name: ")
  data = input("Enter data to write: ")
  try:
    with open(filename, "w") as f:
      f.write(data + "\n")
    print("Data written successfully!")
  except OSError as e:
    print(f"Error writing to file: {e}")


def read_file():
  filename = input("Enter file name: ")
  if not os.path.exists(filename):
    print("File does not exist!")
    return
  try:
    with open(filename, "r") as f:
      content = f.read()
    print("File Content:")
    print(content.strip() if content else "[File is empty]")
  except OSError as e:
    print(f"Error reading file: {e}")


def append_file():
  filename = input("Enter file name: ")
  data = input("Enter data to append: ")
  try:
    with open(filename, "a") as f:
      f.write(data + "\n")
    print("Data appended successfully!")
  except OSError as e:
    print(f"Error appending to file: {e}")


def menu():
  while True:
    print("\n============================")
    print("File Operations:")
    print("1. Create a new file")
    print("2. Write to a file")
    print("3. Read from a file")
    print("4. Append to a file")
    print("5. Back to Main Menu")
    choice = input("Enter your choice: ")

    if choice == "1":
      create_file()
    elif choice == "2":
      write_file()
    elif choice == "3":
      read_file()
    elif choice == "4":
      append_file()
    elif choice == "5":
      break
    else:
      print("Invalid choice. Please try again.")


if __name__ == "__main__":
  menu()
