"""
Fundamental Booster
An interactive personal data collector demonstrating input/output,
data types, variables, arithmetic operators, type casting, type(), and id().
"""

from datetime import date


def main():
    print("=" * 52)
    print("             WELCOME TO FUNDAMENTAL BOOSTER")
    print("=" * 52)
    print("This program collects a few details and demonstrates")
    print("Python variables, data types, calculations, and casting.\n")

    # Collect information and convert input strings to suitable data types.
    name = input("Enter your name: ").strip()

    try:
        age = int(input("Enter your age in whole years: "))
        height_m = float(input("Enter your height in meters (e.g. 1.72): "))
        favourite_number = int(input("Enter your favourite whole number: "))
    except ValueError:
        print("\nInvalid input. Age and favourite number must be whole")
        print("numbers, and height must be a number such as 1.72.")
        print("Please run the program again and enter valid values.")
        return

    if age < 0 or height_m <= 0:
        print("\nAge must not be negative and height must be greater than zero.")
        return

    # Calculations using arithmetic operators.
    current_year = date.today().year
    estimated_birth_year = current_year - age
    height_cm = height_m * 100

    print("\n" + "=" * 52)
    print("                    DATA RESULTS")
    print("=" * 52)

    print("\nHello, " + name + "! Thank you for using Fundamental Booster.")
    print(f"Your age is {age} years.")
    print(f"Your height is {height_m:.2f} meters ({height_cm:.1f} centimeters).")
    print(f"Your favourite number is {favourite_number}.")

    print("\n--- Calculations using arithmetic operators ---")
    print(f"Estimated birth year: {estimated_birth_year}")
    print("Note: This is an estimate based on the current year and age;")
    print("the exact year can depend on whether your birthday has passed.")
    print(f"Age + favourite number = {age + favourite_number}")
    print(f"Age - favourite number = {age - favourite_number}")
    print(f"Age * favourite number = {age * favourite_number}")
    if favourite_number != 0:
        print(f"Age / favourite number = {age / favourite_number:.2f}")
        print(f"Age // favourite number = {age // favourite_number}")
        print(f"Age % favourite number = {age % favourite_number}")
    else:
        print("Division, floor division, and modulo by favourite number")
        print("are skipped because division by zero is not allowed.")
    print(f"Favourite number squared = {favourite_number ** 2}")

    # Demonstrate type casting with explicit constructors.
    age_as_float = float(age)
    height_cm_as_integer = int(height_cm)

    print("\n--- Type casting constructors ---")
    print(f"float(age) = {age_as_float} (int converted to float)")
    print(
        f"int(height_cm) = {height_cm_as_integer} "
        "(float converted to int; fractional part is truncated)"
    )

    # Display the type and memory identity of each collected variable.
    variables = [
        ("name", name),
        ("age", age),
        ("height_m", height_m),
        ("favourite_number", favourite_number),
    ]

    print("\n--- Variable type and memory information ---")
    print(f"{'Variable':<20} {'Value':<22} {'Data type':<15} Memory ID")
    print("-" * 78)
    for variable_name, value in variables:
        print(
            f"{variable_name:<20} {str(value):<22} "
            f"{type(value).__name__:<15} {id(value)}"
        )

    print("\n--- Summary ---")
    print(f"Name: {name}")
    print(f"Age: {age} years")
    print(f"Height: {height_m:.2f} m")
    print(f"Favourite number: {favourite_number}")
    print("\nThank you for using Fundamental Booster!")
    print("Keep exploring and learning Python. Goodbye!")


if __name__ == "__main__":
    main()
