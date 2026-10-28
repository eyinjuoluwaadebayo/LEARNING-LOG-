
def Kelvin_to_Celsius(s):
    return s - 273.15


def Celsius_to_Kelvin(z):
    return z + 273.15


def Fahrenheit_to_Celsius(y):
    return (y - 32) * (5 / 9)


def Celsius_to_Fahrenheit(x):
    return (x * 1.8) + 32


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
            x = float(input("Enter Celsius temperature: "))
            solving = Celsius_to_Fahrenheit(x)
            print(f"Result: {solving:.2f} °F")

        elif option == "2":
            y = float(input("Enter Fahrenheit temperature: "))
            solution = Fahrenheit_to_Celsius(y)
            print(f"Result: {solution:.2f} °C")

        elif option == "3":
            z = float(input("Enter Celsius temperature: "))
            answer = Celsius_to_Kelvin(z)
            print(f"Result: {answer:.2f} K")

        elif option == "4":
            s = float(input("Enter Kelvin temperature: "))
            feedback = Kelvin_to_Celsius(s)
            print(f"Result: {feedback:.2f} °C")

        elif option == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose between 1 and 5.")


main()
