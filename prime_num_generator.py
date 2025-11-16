"""
Program: Prime Number Generator
Author: SHREYA.A.S
Date: 16-11-2025
Purpose: Data Science/AI Internship Assignment - Exercise 2

Description:
    This program identifies and displays all prime numbers within a range specified by the user. 
    It uses an optimized algorithm to check for prime numbers and formats the results so that 10 primes are shown per line, making the output clean and easy to read.

Features:
Accepts a user-defined start and end range
Ensures that both inputs are valid positive integers
Uses an efficient algorithm to detect prime numbers
Outputs the results in well-formatted rows (10 numbers per line)
Provides clear error messages for all invalid inputs
"""

def is_prime(number):
    """
    Checks if a number is prime
    Returns True if prime, False otherwise
    """
    # Numbers less than 2 are not prime
    if number < 2:
        return False
    
    # 2 is the only even prime number
    if number == 2:
        return True
    
    # Even numbers greater than 2 are not prime
    if number % 2 == 0:
        return False
    
    # Check odd divisors up to square root of number
    # If number has a divisor, it must be <= sqrt(number)
    for i in range(3, int(number ** 0.5) + 1, 2):
        if number % i == 0:
            return False
    
    return True

def find_primes_in_range(start, end):
    """
    Finds all prime numbers between start and end (inclusive)
    Returns a list of prime numbers
    """
    primes = []
    
    # Iterate through the range and check each number
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    
    return primes

def display_primes(primes):
    """
    Displays prime numbers in formatted output (10 numbers per line)
    """
    if not primes:
        print("No prime numbers found in the given range.")
        return
 
    print(f"Found {len(primes)} prime number(s):")
 
    # Display 10 primes per line
    for i in range(0, len(primes), 10):
        # Get slice of up to 10 primes
        line_primes = primes[i:i+10]
        # Format each number to be right-aligned in 8 spaces
        formatted_line = "  ".join(f"{prime:>6}" for prime in line_primes)
        print(formatted_line)
    
    print("=" * 80)

def validate_positive_integer(value_str, name):
    """
    Validates if a string represents a positive integer
    Returns the integer if valid, raises ValueError otherwise
    """
    try:
        # Convert string to integer
        value = int(value_str)
        
        # Check if positive
        if value <= 0:
            raise ValueError(f"{name} must be a positive integer!")
        
        return value
    except ValueError as e:
        # Re-raise with clear message if conversion fails
        if "invalid literal" in str(e):
            raise ValueError(f"{name} must be a valid integer!")
        raise

def main():
    """
    Main function that orchestrates the prime number generator
    """
    print("=" * 80)
    print("PRIME NUMBER GENERATOR")
    
    while True:
        try:
            # Get start of range from user
            start_input = input("\nEnter the start of range (positive integer): ").strip()
            start = validate_positive_integer(start_input, "Start value")
            
            # Get end of range from user
            end_input = input("Enter the end of range (positive integer): ").strip()
            end = validate_positive_integer(end_input, "End value")
            
            # Validate that start <= end
            if start > end:
                print("❌ Error: Start value must be less than or equal to end value!")
                continue
            
            # Find all primes in the range
            print(f"\nSearching for prime numbers between {start} and {end}...")
            primes = find_primes_in_range(start, end)
            
            # Display the results
            display_primes(primes)
            
            break  # Exit loop after successful execution
            
        except ValueError as e:
            # Handle validation errors
            print(f"❌ Error: {str(e)}")
            print("Please try again.")
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\n⚠️ Program interrupted by user.")
            break
        except Exception as e:
            # Handle any unexpected errors
            print(f"❌ An unexpected error occurred: {str(e)}")
            print("Please try again.")

if __name__ == "__main__":
    main()
    
"""
This Prime Number Generator demonstrates:
✓ A reliable prime-checking algorithm
✓ Strong input validation for positive integers
✓ Faster computation using square-root optimization
✓ Easy-to-read, structured output formatting
✓ Robust error handling for unexpected inputs

Overall, the program efficiently computes all prime numbers within any given range and 
presents them in a clear, user-friendly format.
"""    