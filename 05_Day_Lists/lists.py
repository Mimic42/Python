empty_list = list();
print(len(empty_list))

fruits=['banana', 'orange','mango','lemon']
vegetables=['tomato','potato','cabbage','onion','carrot']
products=['milk', 'meat', 'butter','yogurt']
web_tech=['HTML','CSS','JS','React','Redux', 'Node','MongoDB']
countries=['India', 'Ireland','Estonia','Norway', 'Sweden']

print("Fruits:",fruits)
print("number of fruits:", len(fruits))
print("vegetables", vegetables)
print("Number of vegetables", len(vegetables))
print("Animal products",products)
print("Number of Animal products",len(products))
print("web tech",web_tech)
print("Number of web tech",len(web_tech))
print("countries:", countries)
print("Number of countries", len(countries))

first_fruit = fruits[0]
print(first_fruit)
second_fruit = fruits[1]
print(second_fruit)
index = len(fruits)-1;
last_fruit = fruits[index]
print(last_fruit)


allfruits = fruits[0:4]
print(allfruits)
all_fruits = fruits[0:]
print(all_fruits)

fruits[0] = "avacado"
print(fruits)
fruits.append('apple')
print(fruits)

does_exist = 'banana' in fruits
print(does_exist)
does_exist = 'lime' in fruits
print(does_exist)

fruits.insert(2,'strawberry')
print(fruits)

fruits.remove('strawberry')
print(fruits)

del fruits[1]
print(fruits)

del fruits
# print(fruits) #Gives error

fruits = ['banana', 'orange','mango','lemon']
fruits_copy = fruits.copy()
print(fruits_copy)
fruits.clear()
print(fruits_copy)
print(fruits)

positive_numbers = [1,2,3,4,5]
zero = [0]
negative_numbers = [-5,-4,-3,-2,-1]
integers = negative_numbers + zero + positive_numbers
print(integers)
fruits_and_vegetables = fruits_copy + vegetables
print(fruits_and_vegetables)

num1 = [0,1,2,3]
num2 = [4,5,6]
num1.extend(num2)
print("Numbers",num1)

negative_numbers.extend(zero)
negative_numbers.extend(positive_numbers)
print('integers', negative_numbers)
fruits_copy.extend(vegetables)
print(fruits_copy)

print(fruits_copy.count('orange'))
age=[22,23,24,25,26]
print(age.index(24))

fruits_copy.reverse()
print(fruits_copy)

age.reverse()
print(age)

fruits_copy.sort()
print(fruits_copy)

age.sort()
print(age)
age.sort(reverse=True)
print(age)
