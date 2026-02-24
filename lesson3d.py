#marks grading system
#as the user to enter the marks
marks= float (input("Enter students marks"))
if marks>100:
    print("invalid marks")

elif marks>0 and marks>=30:
    print("you can do better")

elif marks>30 and marks<=50:
    print("pull up your socks")

elif marks>50 and marks<=80:
    print("work smart")

else:
    print("excellent")               