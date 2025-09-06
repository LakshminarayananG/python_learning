def fizzbuzz(n):
    """FizzBuzz implementation using a more concise approach."""
    for i in range(1, n + 1):
        output = ""
        if i % 3 == 0:
            output += "Fizz"
        if i % 5 == 0:
            output += "Buzz"
        print(output if output else str(i))

# Get user input and execute
try:
    n = int(input("Enter a positive integer: "))
    if n > 0:
        fizzbuzz(n)
    else:
        print("Please enter a positive integer.")
except ValueError:
    print("Invalid input. Please enter a valid integer.")