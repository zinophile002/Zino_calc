
import math
import statistics


def calculate(choice, numbers):

    if choice == "addition":
        return sum(numbers)

    elif choice == "subtraction":
        return numbers[0] - numbers[1]

    elif choice == "division":
        if numbers[1] == 0:
            raise ValueError("Cannot divide by zero")
        return numbers[0] / numbers[1]

    elif choice == "multiplication":
        return numbers[0] * numbers[1]

    elif choice == "square_root":
        if numbers[0] < 0:
            raise ValueError("Cannot calculate square root of a negative number")
        return math.sqrt(numbers[0])

    elif choice == "modulus":
        if numbers[1] == 0:
            raise ValueError("Cannot use zero as modulus")
        return numbers[0] % numbers[1]

    elif choice == "variance":
        if len(numbers) < 2:
            raise ValueError("Enter at least two numbers")
        return statistics.variance(numbers)

    elif choice == "standard_deviation":
        if len(numbers) < 2:
            raise ValueError("Enter at least two numbers")
        return statistics.stdev(numbers)

    elif choice == "factorial":
        if numbers[0] < 0 or not float(numbers[0]).is_integer():
            raise ValueError("Enter a non-negative whole number")
        return math.factorial(int(numbers[0]))

    else:
        raise ValueError("Invalid operation")


        
