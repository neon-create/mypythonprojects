import math
def area_of_wall(width, height, coverage):
    print(math.ceil((width * height) / coverage))
width = int(input("Enter width: "))
height = int(input("Enter height: "))
area_of_wall(width, height, 4)