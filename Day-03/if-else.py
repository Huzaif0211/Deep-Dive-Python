weight = float(input("Enter weight in Kgs: "))
height = float(input("Enter height in meters: "))

bmi = weight / (height**2)

if bmi < 18.5:
    print("Underweight")
elif bmi >= 18.5 and bmi <= 24.9:
    print("Normal weight")
elif bmi >= 25.0 and bmi <= 29.9:
    print("Overweight")
else:
    print("Obese")
