#premium rates
Gross_income=float(input("Enter income"))
if Gross_income<0:
  print("invalid")

elif Gross_income<5999:
  print(" monthly contribution is 150.00") 

elif Gross_income>=6000 and Gross_income<7999:
    print("monthly contribution is 300.00") 

elif Gross_income>=8000 and Gross_income<11999:
  print("monthly contribution is 400.00") 

elif Gross_income>=12000 and Gross_income<14999:
  print("monthly contribution is 500.00") 

elif Gross_income>=15000 and Gross_income<19999:
  print("monthly contribution is 600.00") 

elif Gross_income>=20000 and Gross_income<24999:
  print("monthly contribution is 750.00")

elif Gross_income>=25000 and Gross_income<29999:
  print("monthly contribution is 850.00") 

elif Gross_income>=30000 and Gross_income<49999:
  print("monthly contribution is 1000.00")

elif Gross_income>=50000 and Gross_income<99999:
  print("monthly contribution is 1500.00")

else:
  print("monthly contribution is 2000.00")   



       
       
     
   



