def calculate_sum(numbers):
    """Calculate the sum of a list of numbers."""
    return sum(numbers)

def is_even(n):
    """Check if a number is even."""
    return n % 2 == 0

def fibonacci(n):
    """Generate fibonacci sequence up to n terms."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib[:n]

if __name__ == "__main__":
    print("Sum of [1, 2, 3, 4, 5]:", calculate_sum([1, 2, 3, 4, 5]))
    print("Is 10 even?", is_even(10))
    print("Fibonacci sequence (10 terms):", fibonacci(10))
