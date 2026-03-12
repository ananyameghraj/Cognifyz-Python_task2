def generate_fibonacci(n: int):
    """
    Generate and print the Fibonacci sequence up to n terms.
    """
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

if __name__ == '__main__':
    try:
        terms = int(input("Enter the number of terms for the Fibonacci sequence: "))
        if terms <= 0:
            print("Please enter a positive integer.")
        else:
            fib_seq = generate_fibonacci(terms)
            print("Fibonacci sequence:")
            print(' '.join(str(num) for num in fib_seq))
    except ValueError:
        print("Please enter a valid integer.")