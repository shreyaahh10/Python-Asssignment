"""
Program: Age Calculator
Author: SHREYA.A.S
Date: 16-11-2025
Purpose: Data Science/AI Internship Assignment - Exercise 1

Description:
    This program calculates a person’s age based on their birth date and also converts the 
    date from the US format (mm/dd/yyyy) to the European format (dd/mm/yyyy). 
    It includes strong input validation and error handling to ensure smooth and reliable performance.
    
Key Features:
Accepts birth dates in mm/dd/yyyy format
Validates both the format and the actual date values
Calculates the current age accurately
Converts the date into dd/mm/yyyy format
Displays clear, helpful error messages for invalid inputs
"""
from datetime import datetime

def validate_date(date_string, format_string):
    """
    Validates if the given date string matches the specified format
    Returns True if valid, False otherwise
    """
    try:
        # Try to parse the date string with the given format
        datetime.strptime(date_string, format_string)
        return True
    except ValueError:
        # If parsing fails, the date is invalid
        return False

def calculate_age(birth_date):
    """
    Calculates age in years from birth date to current date
    """
    # Get today's date
    today = datetime.now()
    
    # Calculate age in years
    age = today.year - birth_date.year
    
    # Adjust age if birthday hasn't occurred this year yet
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    
    return age

def convert_to_european_format(birth_date):
    """
    Converts date from mm/dd/yyyy to dd/mm/yyyy format
    """
    # Format the date as dd/mm/yyyy
    return birth_date.strftime("%d/%m/%Y")

def main():
    """
    Main function that orchestrates the age calculation program
    """
    print("=" * 50)
    print("AGE CALCULATOR")
    
    while True:
        try:
            # Get user input for birth date
            birth_date_input = input("\nEnter your birth date (mm/dd/yyyy): ").strip()
            
            # Validate the input format
            if not validate_date(birth_date_input, "%m/%d/%Y"):
                print("❌ Error: Invalid date format. Please use mm/dd/yyyy format.")
                continue
            
            # Parse the birth date
            birth_date = datetime.strptime(birth_date_input, "%m/%d/%Y")
            
            # Check if birth date is in the future
            if birth_date > datetime.now():
                print("❌ Error: Birth date cannot be in the future!")
                continue
            
            # Calculate age
            age = calculate_age(birth_date)
            
            # Convert to European format
            european_format = convert_to_european_format(birth_date)
            
            # Display results
            print("RESULTS")
            print(f"Birth Date (US Format)      : {birth_date_input}")
            print(f"Birth Date (European Format): {european_format}")
            print(f"Current Age                 : {age} years")
            print("=" * 50)
            
            break  # Exit the loop after successful calculation
            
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
CONCLUSION
This Age Calculator program demonstrates:
✓ Effective use of Python’s datetime module
✓ Proper input validation and format checking
✓ Accurate age calculation, including leap years and birthday logic
✓ Smooth conversion between US and European date formats
✓ Robust error handling for incorrect or malformed inputs

Overall, the program fulfills all requirements of Exercise 1, handles edge cases well, 
and provides a user-friendly experience.
"""