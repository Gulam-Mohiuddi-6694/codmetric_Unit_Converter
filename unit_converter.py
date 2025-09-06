# --- Conversion functions ---
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(lb):
    return lb / 2.20462


# --- Menu-driven program ---
def unit_converter():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Celsius → Fahrenheit")
        print("2. Fahrenheit → Celsius")
        print("3. Kilometers → Miles")
        print("4. Miles → Kilometers")
        print("5. Kilograms → Pounds")
        print("6. Pounds → Kilograms")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "0":
            print("Goodbye!")
            break

        try:
            value = float(input("Enter the value: "))

            if choice == "1":
                print(f"{value} °C = {celsius_to_fahrenheit(value):.2f} °F")
            elif choice == "2":
                print(f"{value} °F = {fahrenheit_to_celsius(value):.2f} °C")
            elif choice == "3":
                print(f"{value} km = {km_to_miles(value):.2f} miles")
            elif choice == "4":
                print(f"{value} miles = {miles_to_km(value):.2f} km")
            elif choice == "5":
                print(f"{value} kg = {kg_to_pounds(value):.2f} lb")
            elif choice == "6":
                print(f"{value} lb = {pounds_to_kg(value):.2f} kg")
            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a number!")

# Run the program
if __name__ == "__main__":
    unit_converter()
