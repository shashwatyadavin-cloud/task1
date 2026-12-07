"""A beginner-friendly calculator and unit/currency converter."""


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def run_calculator():
    first = get_number("First number: ")
    operation = input("Operation (+, -, *, /): ").strip()
    second = get_number("Second number: ")

    if operation == "+":
        result = first + second
    elif operation == "-":
        result = first - second
    elif operation == "*":
        result = first * second
    elif operation == "/":
        if second == 0:
            print("Cannot divide by zero.")
            return
        result = first / second
    else:
        print("Please choose +, -, *, or /.")
        return

    print("Result:", result)


def run_currency_converter():
    source = input("Convert from currency (for example, USD): ").strip().upper()
    target = input("Convert to currency (for example, EUR): ").strip().upper()
    amount = get_number("Amount: ")
    rate = get_number(
        "Exchange rate (units of "
        + target
        + " for 1 "
        + source
        + "): "
    )

    if amount < 0 or rate <= 0:
        print("Amount cannot be negative and the exchange rate must be positive.")
        return

    print(f"{amount:.2f} {source} = {amount * rate:.2f} {target}")
    print("Note: exchange rates are entered manually and are not live.")


def run_unit_converter():
    print("1. Kilometers to miles")
    print("2. Celsius to Fahrenheit")
    choice = input("Choose a conversion: ").strip()

    if choice == "1":
        kilometers = get_number("Kilometers: ")
        print(f"{kilometers} km = {kilometers * 0.621371:.2f} miles")
    elif choice == "2":
        celsius = get_number("Temperature in Celsius: ")
        print(f"{celsius} C = {(celsius * 9 / 5) + 32:.2f} F")
    else:
        print("Please choose 1 or 2.")


def main():
    while True:
        print("\nCalculator & Unit Converter")
        print("1. Calculator")
        print("2. Currency conversion")
        print("3. Unit conversion")
        print("4. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            run_calculator()
        elif choice == "2":
            run_currency_converter()
        elif choice == "3":
            run_unit_converter()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 4.")


if __name__ == "__main__":
    main()
