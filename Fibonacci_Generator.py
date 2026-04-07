"""
HexSoftwares Internship Project
Project: Enhanced Fibonacci Generator
Author: [Yohannes Alemaeyu]
Date: [April 7, 2026]

Description:
This enhanced version of the Fibonacci Generator includes colorful terminal output,
progress display, and input validation to provide a professional and engaging user experience.
"""

import time

# Function to generate Fibonacci for n terms
def fibonacci_n_terms(n):
    a, b = 0, 1
    series = []
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
        print(f"\033[92m{a}\033[0m", end=" ", flush=True)  # Green text
        time.sleep(0.2)  # small delay for progress effect
    print()
    return series

# Function to generate Fibonacci up to max value
def fibonacci_up_to_max(max_value):
    a, b = 0, 1
    series = []
    while a <= max_value:
        series.append(a)
        print(f"\033[94m{a}\033[0m", end=" ", flush=True)  # Blue text
        time.sleep(0.2)
        a, b = b, a + b
    print()
    return series

# Input validation function
def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("\033[91mPlease enter a positive number.\033[0m")  # Red text for errors
            else:
                return value
        except ValueError:
            print("\033[91mInvalid input! Enter a valid number.\033[0m")

def main():
    print("\033[95mWelcome to HexSoftwares Enhanced Fibonacci Generator!\033[0m")  # Magenta text
    print("Choose an option:")
    print("1. Generate n Fibonacci numbers")
    print("2. Generate Fibonacci numbers up to a maximum value")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        n = get_positive_int("Enter the number of terms to generate: ")
        print(f"\033[93mFibonacci Series ({n} terms):\033[0m")
        fibonacci_n_terms(n)
    elif choice == "2":
        max_value = get_positive_int("Enter the maximum value: ")
        print(f"\033[93mFibonacci Series (up to {max_value}):\033[0m")
        fibonacci_up_to_max(max_value)
    else:
        print("\033[91mInvalid choice. Please enter 1 or 2.\033[0m")

if __name__ == "__main__":
    main()