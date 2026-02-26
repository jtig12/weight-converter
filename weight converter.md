# WEIGHT CONVERTER

### DESCRIPTION

    This project aims at converting the weight of a user from pounds to kilograms and viceversa.

### Steps taken to develop the project

---

1. Define inputs in which the user can input there weight and unit of the weight.
   ```py
       weight = float(input("Enter your weight: "))
       unit = input("kilograms or pounds? (K or L): ").upper()
   ```
2. Write a statment that converts weights in kilograms to pounds.
   ```py
       if unit == "k".upper():
           weight *= 2.205
           unit = "lbs."
           print(f'your weight is {weight}{unit}')
   ```
3. Write a statement that convert weights in pounds to kilograms.
   ```py
       elif unit == "l".upper():
           weight /= 2.205
           unit = "kgs."
           print(f'your weight is {weight}{unit}')
   ```

## OUTCOME EXECUTION

![alt text](<project image 3.png>)
