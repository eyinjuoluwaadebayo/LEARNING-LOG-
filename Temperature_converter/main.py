
from converters import (
    kelvin_to_celsius,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    celsius_to_fahrenheit
)


def get_temperature(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None


def convert_and_display(prompt, convert, unit):
    temperature = get_temperature(prompt)
    if temperature is None:
        return

    try:
        result = convert(temperature)
    except ValueError as error:
        print(error)
        return

    print(f"Result: {result:.2f} {unit}")


def main():
    while True:
        print("\n-- Temperature Converter --")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Exit")

        option = input("Pick between 1 and 5: ").strip()

        if option == "1":
            convert_and_display(
                "Enter Celsius temperature: ", celsius_to_fahrenheit, "°F"
            )

        elif option == "2":
            convert_and_display(
                "Enter Fahrenheit temperature: ", fahrenheit_to_celsius, "°C"
            )

        elif option == "3":
            convert_and_display(
                "Enter Celsius temperature: ", celsius_to_kelvin, "K"
            )

        elif option == "4":
            convert_and_display(
                "Enter Kelvin temperature: ", kelvin_to_celsius, "°C"
            )

        elif option == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose between 1 and 5.")


if __name__ == "__main__":
    main()
