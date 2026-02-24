# list- collection of mutable items... can be changed or updated
items=["Mazda","BMW","Toyota","Mistubishi","Isuzu","Honda"]
print(items)

# accessing items in a list
print(items[0])
print(items[1])
print(items[2])
print(items[3])
print(items[4])
print(items[5])

# slicicng
# print from index 0 to 3... There is always a minus one.
print(items[0:4])
# print from index 2 to 4
print(items[2:5])
# print from index 0 to 3
print(items[0:4])
# print from  index 2 and above
print(items[2:])
# print inedx one and above
print(items[1:])
# print from index 4 and below
print(items[:5])

# list- collection of mutable items... can be changed or updated

# lets try to update our list by appending BMW
items.append("BMW")
# print to see the updated list
print(items)
# adding to a specific position
items.insert(2,"Toyota")
print(items)

# deleting an item
items.pop(1)
print(items)

# deleting by the name of the item
items.remove("Toyota")
print(items)




