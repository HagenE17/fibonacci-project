# fibonacci.py - Version 2 (in dev branch)
# This script calculates the first 10 Fibonacci numbers
# and prints them in a user-friendly format.

def calculate_fibonacci(n):
    """Calculates the first n Fibonacci numbers."""
    a, b = 0, 1
    sequence = []
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def display_sequence(sequence):
    """Prints each number in the sequence on a new line."""
    print("Fibonacci Sequence:")
    for number in sequence:
        print(number)


if __name__ == "__main__":
    num_terms = 10
    fib_sequence = calculate_fibonacci(num_terms)
    display_sequence(fib_sequence)
