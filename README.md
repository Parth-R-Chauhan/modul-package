
<div align="center">

# 🧰 Multi-Utility Toolkit
### A Modular Python Application for Everyday Utilities

A menu-driven toolkit for date and time operations, mathematical calculations, random data generation, UUID creation, file handling, and module exploration.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Modular%20Python-success)
![Interface](https://img.shields.io/badge/Interface-CLI-lightgrey)

</div>

---

## 📌 About the Project

**Multi-Utility Toolkit** is a modular, console-based Python project that brings several useful operations together in one application. Each utility category is implemented in a separate module inside the custom `toolkit` package.

The project demonstrates Python packages, modules, imports, reusable functions, exception handling, file operations, and the `if __name__ == "__main__":` entry-point pattern.

## ✨ Features

### 🕒 Datetime and Time Operations
- Display the current date and time.
- Calculate the number of days between two dates.
- Format dates using different `strftime()` formats.
- Measure elapsed time with a stopwatch.
- Run a countdown timer.

### ➗ Mathematical Operations
- Calculate factorials.
- Calculate compound interest.
- Perform sine, cosine, and tangent calculations.
- Calculate the area of a circle, rectangle, or triangle.
- Calculate natural and base-10 logarithms.
- Convert Celsius to Fahrenheit.

### 🎲 Random Data Generation
- Generate a random integer within a range.
- Generate a list of random numbers and display a random sample.
- Generate a random password.
- Generate a six-digit OTP.
- Simulate a coin toss and dice roll.

### 🆔 UUID Generation
- Generate a unique UUID version 4 identifier.

### 📁 File Operations
- Create a text file.
- Write data to a file.
- Read file contents.
- Append data to an existing file.

### 🔍 Module Explorer
- Dynamically import built-in or custom modules using `importlib`.
- Display module attributes using `dir()`.

## 🗂️ Project Structure

```text
multi_utility_toolkit/
│
├── main.py
│
└── toolkit/
    ├── __init__.py
    ├── datetime_utils.py
    ├── math_utils.py
    ├── random_utils.py
    ├── uuid_utils.py
    ├── file_utils.py
    └── explorer_utils.py
```

Keep the filenames and folder names as shown so the imports in `main.py` work correctly.

## 🧩 Module Overview

| File | Responsibility |
|---|---|
| `main.py` | Runs the main menu and connects all utility modules. |
| `toolkit/__init__.py` | Initializes the custom package and exposes its modules. |
| `datetime_utils.py` | Date formatting, date difference, stopwatch, and countdown. |
| `math_utils.py` | Mathematical calculations and temperature conversion. |
| `random_utils.py` | Random numbers, lists, passwords, OTPs, and simulations. |
| `uuid_utils.py` | Generates UUID4 identifiers. |
| `file_utils.py` | Creates, writes, reads, and appends text files. |
| `explorer_utils.py` | Dynamically imports modules and lists their attributes. |

## 🛠️ Technologies and Python Modules

- **Python 3** – Main programming language.
- `datetime` – Date and time operations.
- `time` – Stopwatch and countdown timing.
- `math` – Factorial, trigonometry, logarithms, and constants.
- `random` – Random values, sampling, and simulations.
- `string` – Character sets for password generation.
- `uuid` – UUID version 4 generation.
- `os` – File existence checks and file operations.
- `importlib` – Dynamic module importing.
- `dir()` – Module attribute inspection.

All modules used are part of Python's standard library. No third-party package installation is required.

## ▶️ How to Run

1. Install Python 3.
2. Open a terminal or command prompt.
3. Navigate to the project folder containing `main.py`.
4. Run:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

## 🖥️ Main Menu

```text
============================
Welcome to Multi-Utility Toolkit
============================
Choose an option:
1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit
============================
Enter your choice:
```

Enter an option number to open the corresponding submenu. Use the submenu's back option to return to the main menu.

## 🧠 Python Concepts Demonstrated

- Creating and importing custom Python modules.
- Creating a package with `__init__.py`.
- Organizing code into reusable functions.
- Using Python standard-library modules.
- Menu-driven programming with loops and conditional statements.
- Handling invalid input with `try-except`.
- Reading from and writing to text files.
- Dynamic imports with `importlib`.
- Inspecting module attributes with `dir()`.
- Using the `if __name__ == "__main__":` pattern.

## ⚠️ Notes and Limitations

- Date difference is calculated in days; the function does not calculate a time-of-day difference.
- The compound-interest function calculates the final amount using `P × (1 + r/100)^t`, but currently labels the result **Compound Interest**.
- Passwords and OTPs are generated with the `random` module. This is suitable for a learning demonstration, not security-critical use.
- File operations use the current working directory unless a path is entered.
- Not every invalid range or measurement is handled (for example, a minimum random value greater than the maximum).

## 🚀 Possible Future Improvements

- Add stronger validation for numeric ranges and measurements.
- Use Python's `secrets` module for secure password and OTP generation.
- Allow countdown cancellation.
- Add safer file overwrite confirmation.
- Add automated tests for each utility module.
- Add logging and clearer error messages.

## 🎯 Learning Outcomes

This project provides practical experience in structuring a Python application, separating functionality into modules, creating a reusable package, using standard-library tools, and building an interactive command-line interface.

---

<div align="center">

**Built with Python 🐍**

*Multi-Utility Toolkit — multiple useful tools in one modular application.*

</div>
