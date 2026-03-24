print("Welcome to the Love calculator!")
your_name = input("Enter your name: ")
lovers_name = input("Enter lover's name: ")
names = (your_name + lovers_name).lower()

count_t = names.count("t")
print(f"T:{count_t}")
count_r = names.count("r")
print(f"R:{count_r}")
count_u = names.count("u")
print(f"U:{count_u}")
count_e = names.count("e")
print(f"E:{count_e}")

count_l = names.count("l")
print(f"L:{count_l}")
count_o = names.count("o")
print(f"O:{count_o}")
count_v = names.count("v")
print(f"V:{count_v}")
count_e2 = names.count("e")
print(f"E:{count_e}")

truescore = count_t + count_r + count_u + count_e 
lovescore = count_l + count_o + count_v + count_e2
love_score = int(str(truescore) + str(lovescore))
print(f"Your love score is: {love_score}")
if love_score < 10 or love_score > 85:
    print(f"Your score is {love_score}, you go together like coke and mentos")
elif love_score >= 40 and love_score <= 70:
    print(f"Your score is {love_score}, you are alright together")
else:
    print(f"Your score is {love_score}")