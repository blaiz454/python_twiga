# tuple-collection of immutable items... cannot be changed or updated
counties=("Nairobi","Kiambu","Kajiado","Wajir","Embu","Nakuru")
# accessing items on the list
print(counties)
# slicing
print(counties[1:4]) # kiambu to wajir , minus one
# print items for index 2 to 5
print(counties[2:6])

print(counties[:]) # prints all the counties
print(counties[2:]) # Kajiado to Nakuru
print(counties[:4]) # prints from start to index 4 minus one

#cannot update tuples
#can update lists

