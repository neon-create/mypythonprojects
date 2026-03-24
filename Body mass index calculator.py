print("Welcome to the Body Mass Index (BMI) calculator")
weight = int(input("Enter body weight in kg: "))
height = float(input("Enter height in m: "))
bmi = weight / height**2
print(round(bmi, 2))
if bmi < 18.5:
    print("you are underweight")
elif bmi < 25:
     print("your weight is normal")
elif bmi < 30:
     print("You are overweight")   
elif bmi < 35:
     print("You are obese")
else:
    print("O ti ja scale")