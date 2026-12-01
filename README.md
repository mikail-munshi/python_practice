# Python Basics & Problem Solving Practice

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Problem Solving](https://img.shields.io/badge/Problem%20Solving-8B0000?style=for-the-badge)
![Git](https://img.shields.io/badge/Git-F05033?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-121011?style=for-the-badge&logo=github&logoColor=white)

A collection of beginner-level **Python** practice codes and problem solutions, built after learning C++ basics and solving problems with the STL. It covers variables, input handling, operators, conditionals, and loops, along with small problem-solving exercises.

## Features

* **Variables & Data Types (`variable.ipynb`)**: Notebook covering variables, `type()` checks (`int`, `str`, `float`, `bool`), case-sensitive names, `input()`, type casting vs automatic type conversion, arithmetic and comparison operators, `and` logic, operator precedence, and splitting a line of input with `split()`.
* **Conditionals & Loops (`module2.ipynb`)**: Notebook covering nested `if` / `else`, `elif` chains, combining conditions with `and`, `for` loops with `range(start, end, step)`, nested loops, `while` loops, and `break` / `continue`. Ends with output-tracing exercises for loops.
* **Practice (`test.py`)**: Small script on variables, printing multiple values, and basic data types.
* **Digits Summation (`Digits_Summation.py`)**: Reads two numbers and prints the sum of their last digits using the modulus operator (`% 10`).
* **Even, Odd, Positive, Negative (`C_Even_Odd_Positive_and_Negative.py`)**: Reads `n` numbers and counts how many are even, odd, positive, and negative using a loop and `if` / `elif`.
* **Max and Min (`K_Max_and_Min.py`)**: Finds the minimum and maximum of three numbers using only comparisons.
* **Digits (`Q_Digits.py`)**: For each test case, prints the digits of a number from last to first using a `while` loop with `% 10` and division by 10.
* **Sensor Calibrator, Min-Max Scaling (`Sensor_Calibrator_Min_Max_Scaling.py`)**: Normalizes a value using `(x - min) / (max - min)` and prints the result rounded to 2 decimal places with an f-string.
* **Smart Light Pilot (`Smart_Light_Pilot.py`)**: Compares a brightness value against a threshold and prints `ON` or `OFF`.

## Project Structure

```text
python_practice/
├── variable.ipynb                           # Variables, types, input, operators
├── module2.ipynb                            # Conditionals, loops, break/continue
├── test.py                                  # Variables & data types practice
├── Digits_Summation.py                      # Sum of last digits of two numbers
├── C_Even_Odd_Positive_and_Negative.py      # Count even, odd, positive, negative
├── K_Max_and_Min.py                         # Min and max of three numbers
├── Q_Digits.py                              # Print digits of a number in reverse
├── Sensor_Calibrator_Min_Max_Scaling.py     # Min-max scaling with 2-decimal output
├── Smart_Light_Pilot.py                     # ON/OFF decision using a threshold
└── README.md                                # Project documentation
```

## Learnings

Solving these problems provided hands-on experience with:

* Taking input with `input()` and splitting multiple values from one line using `split()`.
* Converting input with `int()` and `float()`, and understanding implicit type conversion (`int` to `float`).
* Using arithmetic, comparison, and logical operators, and understanding operator precedence.
* Controlling program flow with `if` / `elif` / `else`, including nested conditions.
* Looping with `for` and `range(start, end, step)`, nested `for` loops, and `while` loops.
* Using `break` to stop a loop early and `continue` to skip an iteration.
* Extracting digits with `% 10` and integer division (`// 10`).
* Formatting output with f-strings (`f"{ans:.2f}"`) and `round()`.
* Controlling `print()` with the `end` argument to stay on the same line.
* Solving beginner problems from online judges like Codeforces.

## Upcoming Topics

* Data structures (lists, tuples, sets, dictionaries)
* Functions
* File handling and more
