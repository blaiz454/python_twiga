username="Admin"
password="1234"

for attempt in range(1,4):
  username=input("Enter Username:")
  password=input("Enter Password:")

  if username==username and password==password:
   print("log in successful")
  break
else:
 print("invalid details")
else:
print("Account locked")
 
  

