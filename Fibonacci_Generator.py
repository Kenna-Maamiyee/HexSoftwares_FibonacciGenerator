"""
HexSoftwares Internship Project
Project: Fibonacci Generator
Author: [Yohannes Alemaeyhu]
Date: [April 7, 2026]

Description:
This program generates the Fibonacci series either for a given number of terms
or up to a specified maximum value. Designed for learning and submission
purposes during the HexSoftwares internship.
"""

def fibonacci_n_terms(n):
    """
    Generate Fibonacci series for n terms
    :param n: Number of terms to generate
    :return: List containing the Fibonacci series
    """
    series = []
    a, b = 0, 1
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series

def fibonacci_up_to_max(max_value):
    """
    Generate Fibonacci series up to a maximum value
    :param max_value: Maximum value for the series
    :return: List containing the Fibonacci series
    """
    series = []
    a, b = 0, 1
    while a <= max_value:
        series.append(a)
        a, b = b, a + b
    return series

def main():
    print("Welcome to HexSoftwares Fibonacci Generator")
    print("Choose an option:")
    print("1. Generate n Fibonacci numbers")
    print("2. Generate Fibonacci numbers up to a maximum value")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        n = int(input("Enter the number of terms to generate: "))
        series = fibonacci_n_terms(n)
        print(f"Fibonacci Series ({n} terms): {series}")
    elif choice == "2":
        max_value = int(input("Enter the maximum value: "))
        series = fibonacci_up_to_max(max_value)
        print(f"Fibonacci Series (up to {max_value}): {series}")
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()