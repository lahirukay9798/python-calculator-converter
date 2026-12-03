#identification_and_Welcome
Name = input("Enter Your Name Here: ")
print("Welcome ", Name , )

#users_purpose
Purpose = input("What do you want to do?: ")
if Purpose == "calculate":
    print("Your Calculator is Ready ", Name)
    NUM1 = float(input("Enter Value: "))
    OP = input("Select Operator: ")
    NUM2 = float(input("Enter Value: "))

    if OP == "+":
        Result = NUM1 + NUM2
        print(Result)

    elif OP == "-":
        Result = NUM1 - NUM2
        print(Result)

    elif OP == "*":
        Result = NUM1 * NUM2
        print(Result)

    elif OP == "/":
        Result = NUM1 / NUM2
        print(Result)

    else: print("Invalid Operator")

elif Purpose == "LKR":
    USD = float(input("How many USD: "))
    LKR = USD * 300
    print("You Have: ", LKR,"LKR")

else: print("Wrong Input")