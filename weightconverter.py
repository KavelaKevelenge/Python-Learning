#Practicing if statements
#weight converter

weight= float(input("Enter your weight: "))
unit = input("Enter Kg or Grams: ")

if unit =="Kg":
    weight= weight * 1000
    unit="grams"
    print(f"Your weight is {round(weight, 2)}{unit}")

elif unit =="Grams":
    weight= weight / 1000
    unit="kgs"
    print(f"Your weight is {round(weight, 2)}{unit}")

else:
    print(f"{unit} is not valid")