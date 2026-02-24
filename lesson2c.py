# Dictionary - stores values in key-value approach
person={
    'name':'Mark',
    'age': 24,
    'color':'chocolate',
    'height':6.7,
    'occupation':'Engineer',
    'gender':'Male'
}

print(person)
print(person['name'])
print(person['color'])
print(person['age'])
print(person['height'])

# append
person['weight'] = 45.4
print(person)

# update
person['age'] =50
print(person)

#remove
del person['color']
print(person)