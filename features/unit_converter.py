
NAME = "Unit converter"

CONVERSIONS = {
    "1": ("Kilometres to miles", lambda x: x * 0.621371),
    "2": ("Miles to kilometres", lambda x: x / 0.621371),
    "3": ("Celsius to Fahrenheit", lambda x: x * 9 / 5 + 32),
    "4": ("Fahrenheit to Celsius", lambda x: (x - 32) * 5 / 9),
    "5": ("Kilograms to pounds", lambda x: x * 2.20462),
}


def run():
    for key, (label, _) in CONVERSIONS.items():
        print(f"{key}. {label}")

    choice = input("Choose conversion: ").strip()

    if choice not in CONVERSIONS:
        print("Invalid choice.")
        return

    try:
        value = float(input("Enter value: "))
    except ValueError:
        print("Please enter a number.")
        return

    label, func = CONVERSIONS[choice]
    print(f"{label}: {value} -> {func(value):.2f}")
