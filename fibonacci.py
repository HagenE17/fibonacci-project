# fibonacci.py - Version 1
# This script calculates the first 10 Fibonacci numbers.

def calculate_fibonacci(n):
    """Calculates the first n Fibonacci numbers."""
    a, b = 0, 1
    sequence = []
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence


if __name__ == "__main__":
    num_terms = 10
    fib_sequence = calculate_fibonacci(num_terms)
    print(f"The first {num_terms} Fibonacci numbers are:")
    print(fib_sequence)
