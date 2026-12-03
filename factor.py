# Function to find all factors of a number
def get_factors(n):
    if n < 1:
        raise ValueError("n must be a positive integer")
    factors = []
    # Check from 1 up to sqrt(n) for efficiency
    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            factors.append(i)
            if i != n // i:  # Avoid duplicate for perfect squares
                factors.append(n // i)
    return sorted(factors)

# Main program
num = int(input("Enter a whole number: "))
if num % 2 ==  int:
    print("Its even")
print(f"{num} -> {get_factors(num)}")

