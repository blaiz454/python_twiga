#nested if- it contains a condition in another condition
age=int(input("Enter your age:"))
weight=float(input("Enter your weight"))

if age>=15:
    if weight>=56:
        print("you can donate blood")
    else:
        print("you are under weight")  

else:
    print("you are under age")          
        

