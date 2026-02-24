# Error handling-This is the process of identifying errors that occur and telling the program what to do instead of crashing.
#try...except
num=10
try:
    div=num/0
    print(div)
except:
    print("cant divide by zero")    