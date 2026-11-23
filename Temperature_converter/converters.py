
ABSOLUTE_ZERO_CELSIUS = -273.15
ABSOLUTE_ZERO_FAHRENHEIT = -459.67


def kelvin_to_celsius(kelvin):
    if kelvin < 0:
        raise ValueError("Kelvin temperature cannot be below absolute zero (0 K).")
    return kelvin - 273.15


def celsius_to_kelvin(celsius):
    if celsius < ABSOLUTE_ZERO_CELSIUS:
        raise ValueError("Celsius temperature cannot be below absolute zero (-273.15 °C).")
    return celsius + 273.15


def fahrenheit_to_celsius(fahrenheit):
    if fahrenheit < ABSOLUTE_ZERO_FAHRENHEIT:
        raise ValueError("Fahrenheit temperature cannot be below absolute zero (-459.67 °F).")
    return (fahrenheit - 32) * (5 / 9)


def celsius_to_fahrenheit(celsius):
    if celsius < ABSOLUTE_ZERO_CELSIUS:
        raise ValueError("Celsius temperature cannot be below absolute zero (-273.15 °C).")
    return (celsius * 1.8) + 32
