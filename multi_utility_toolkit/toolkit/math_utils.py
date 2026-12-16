import math


def calculate_factorial():
  try:
    num = int(input("Enter a number: "))
    if num < 0:
      print("Factorial is not defined for negative numbers.")
    else:
      print(f"Factorial: {math.factorial(num)}")
  except ValueError:
    print("Invalid input! Enter an integer.")


def solve_compound_interest():
  try:
    p = float(input("Enter principal amount: "))
    r = float(input("Enter rate of interest (in %): "))
    t = float(input("Enter time (in years): "))
   
    amount = p * ((1 + (r / 100)) ** t)
    print(f"Compound Interest: {amount:.2f}")
  except ValueError:
    print("Invalid numerical input.")


def trigonometric_calculations():
  try:
    angle = float(input("Enter angle in degrees: "))
    rad = math.radians(angle)
    print(f"sin({angle}°) = {math.sin(rad):.4f}")
    print(f"cos({angle}°) = {math.cos(rad):.4f}")
    print(f"tan({angle}°) = {math.tan(rad):.4f}")
  except ValueError:
    print("Invalid angle input.")


def area_of_shapes():
  print("1. Circle  2. Rectangle  3. Triangle")
  shape = input("Choose shape (1-3): ")
  try:
    if shape == "1":
      r = float(input("Enter radius: "))
      print(f"Area of Circle: {math.pi * (r ** 2):.2f}")
    elif shape == "2":
      l = float(input("Enter length: "))
      w = float(input("Enter width: "))
      print(f"Area of Rectangle: {l * w:.2f}")
    elif shape == "3":
      b = float(input("Enter base: "))
      h = float(input("Enter height: "))
      print(f"Area of Triangle: {0.5 * b * h:.2f}")
    else:
      print("Invalid shape choice.")
  except ValueError:
    print("Invalid measurement input.")


def logarithm_and_conversions():
  print("1. Natural & Base-10 Logarithm  2. Celsius to Fahrenheit")
  opt = input("Choose option (1-2): ")
  try:
    if opt == "1":
      val = float(input("Enter a positive number: "))
      if val <= 0:
        print("Number must be greater than 0.")
      else:
        print(f"ln({val}) = {math.log(val):.4f}")
        print(f"log10({val}) = {math.log10(val):.4f}")
    elif opt == "2":
      c = float(input("Enter temperature in Celsius: "))
      f = (c * 9 / 5) + 32
      print(f"{c}°C = {f:.2f}°F")
    else:
      print("Invalid option.")
  except ValueError:
    print("Invalid numerical input.")


def menu():
  while True:
    print("\n============================")
    print("Mathematical Operations:")
    print("1. Calculate Factorial")
    print("2. Solve Compound Interest")
    print("3. Trigonometric Calculations")
    print("4. Area of Geometric Shapes")
    print("5. Logarithms & Unit Conversions")
    print("6. Back to Main Menu")
    choice = input("Enter your choice: ")

    if choice == "1":
      calculate_factorial()
    elif choice == "2":
      solve_compound_interest()
    elif choice == "3":
      trigonometric_calculations()
    elif choice == "4":
      area_of_shapes()
    elif choice == "5":
      logarithm_and_conversions()
    elif choice == "6":
      break
    else:
      print("Invalid choice. Please try again.")


if __name__ == "__main__":
  menu()
