try:
    hours = float(input("Enter hours: "))
except ValueError:
     print("Error, Please enter numeric value for rate")
     quit()

try:
    rate =  float(input("Enter rate: "))
except ValueError:
    print("Error, Please enter numeric value for rate")
    quit()


overtime = hours - 40
overtime2 = overtime * 1.5
if overtime2 > 0:
        if hours <= 40:
            print (f"Pay: {round(hours * rate + overtime2 * rate, 2)}")
        else:
            print (f"Pay: {round(40 * rate + overtime2 * rate, 2)}")
       
else:
        print (f"Pay: {round(hours * rate, 2)}")


