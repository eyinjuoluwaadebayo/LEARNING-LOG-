
from converters import (
    kelvin_to_celsius,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    celsius_to_fahrenheit
)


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
            celsius = float(input("Enter Celsius temperature: "))

            if celsius < -273.15:
                print("Invalid temperature. It cannot be below absolute zero.")
                continue

            result = celsius_to_fahrenheit(celsius)
            print(f"Result: {result:.2f} °F")

        elif option == "2":
            fahrenheit = float(input("Enter Fahrenheit temperature: "))

            if fahrenheit < -459.67:
                print("Invalid temperature. It cannot be below absolute zero.")
                continue

            result = fahrenheit_to_celsius(fahrenheit)
            print(f"Result: {result:.2f} °C")

        elif option == "3":
            celsius = float(input("Enter Celsius temperature: "))

            if celsius < -273.15:
                print("Invalid temperature. It cannot be below absolute zero.")
                continue

            result = celsius_to_kelvin(celsius)
            print(f"Result: {result:.2f} K")

        elif option == "4":
            kelvin = float(input("Enter Kelvin temperature: "))

            if kelvin < 0:
                print("Invalid temperature. Kelvin cannot be negative.")
                continue

            result = kelvin_to_celsius(kelvin)
            print(f"Result: {result:.2f} °C")

        elif option == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose between 1 and 5.")


if __name__ == "__main__":
    main()
  
