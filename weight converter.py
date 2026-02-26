# wieght converter

weight = float(input("Enter your weight: "))
unit = input("kilograms or pounds? (K or L): ").upper()


if unit == "k".upper():
    weight *= 2.205
    unit = "lbs."
    print(f'your weight is {weight}{unit}')
elif unit == "l".upper():
    weight /= 2.205
    unit = "kgs."
    print(f'your weight is {weight}{unit}')
else:
    print(f"{unit} was not valid")
