# A dictionary is a collection of unordered, modifiable(mutable) paired (key: value) data type.
# Like an object

empty_dict = {}
dct = {'key1':'value1', 'key2':'value2','key3':'value3'}
print(dct)

person={
    'first_name':'Prajwal',
    'last_name':'Krishnaiah',
    'age':1000,
    'country':'Ireland',
    'skills':['JavaScript', 'Python','React','Java'],
    'address':{
        'street':'BCD street',
        'postcode':'111111',
    }
}

print(person)

#length of dictionary
print(len(dct))
print(len(person))

#access referring items
print(dct['key2'])
print(person['country'])
print(person['last_name'])

# Accessing an item by key name raises an error if the key does not exist. 
# To avoid this error first we have to check if a key exist or we can use the get method. 
# The get method returns None, which is a NoneType object data type, if the key does not exist.

print(dct.get('key4'))
print(person.get('middle_name'))

# Adding items to a dictionary
dct['key4']='value4'
print(dct)
person['job']='searching'
person['skills'].append('HTML')
print(person)

# Modify dictionary
dct['key1']='value-one'
print(dct)
person['age']=200000
print(person)

# Removing Key and Value Pairs from a Dictionary
# pop(key): removes the item with the specified key name:
# popitem(): removes the last item
# del: removes an item with specified key name

dct.pop('key1')
print(dct)
dct.popitem()
print(dct)
del dct['key2']
print(dct)

person.pop('first_name')
print(person)
person.popitem()
print(person)
del person['skills']
print(person)

# Clearing a dictionary
print(dct.clear())

# Getting Dictionary Keys as a List
keys=person.keys()
print(keys)

# Getting Dictionary Values as a List
values=person.values()
print(values)
