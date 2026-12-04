# Fundamental Booster

## Objective
Fundamental Booster is an interactive Python personal data collector. It captures a user's name, age, height, and favourite number, performs calculations, and displays each variable's value, data type, and memory identity.

## Requirements
- Python 3.8 or later
- No third-party packages are required.

## How to run
1. Save `fundamental_booster.py` to your computer.
2. Open a terminal or command prompt in the folder containing the file.
3. Run:

   ```bash
   python fundamental_booster.py
   ```

   On some systems, use `python3 fundamental_booster.py`.

## Program flow

### 1. Welcome and instructions
The program displays a welcome message and briefly explains its purpose.

### 2. Collect information
The user enters:
- Name (`str`)
- Age in whole years (`int`)
- Height in meters (`float`)
- Favourite number (`int`)

The program converts the entered text to the required numeric types and handles invalid numeric input.

### 3. Data processing
The program demonstrates arithmetic operators:
- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)
- Floor division (`//`)
- Modulo (`%`)
- Exponentiation (`**`)

It estimates the birth year by subtracting age from the current year, and converts height from meters to centimeters. Division-related calculations are skipped if the favourite number is zero.

### 4. Type casting
The program explicitly demonstrates:
- `float(age)`: converts the integer age to a float.
- `int(height_cm)`: converts the height in centimeters to an integer. Python truncates the fractional part; it does not round it.

### 5. Display results
The program prints a friendly summary and uses `type()` and `id()` to display the data type and memory identity of each collected variable.

### 6. Exit message
The program ends with a thank-you message.

## Assumptions
- Age and favourite number must be whole numbers.
- Height is entered in meters and must be greater than zero.
- Age cannot be negative.
- The estimated birth year is `current year - age`. It is approximate because the program does not ask whether the user's birthday has already occurred this year.
- `id()` displays the identity value for an object during the current program run. Its value can differ between runs and Python implementations.
- If the favourite number is zero, division, floor division, and modulo by that number are skipped to avoid division-by-zero errors.

## Files
- `fundamental_booster.py` — Python source code.
- `README.md` — Project documentation and run instructions.
