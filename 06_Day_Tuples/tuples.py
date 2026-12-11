# A tuple is a collection of different data types which is ordered and unchangeable (immutable)

empty_tuple=()
empty_tuple=tuple()

tp1=('item1', 'item2','item3')
fruits=('banana','orange','mango','lemon')

print(len(tp1))

first_fruit = fruits[0]
print(first_fruit)
last_index = len(fruits) -1
last_fruit = fruits[last_index]
print(last_fruit)

first_tp = tp1[-3]
second_tp = tp1[-2]
print(first_tp)
print(second_tp)

#Changing tuple to list
lst = list(tp1)
print(lst)

#Check an item is present
print('orange' in fruits)
print('strawberry' in fruits)

tp2=('item4', 'item5', 'item6')
tp=tp1+tp2
print(tp)

vegetables=('Tomato', 'Cabbage', 'Onion')
fruits_and_vegetables = fruits+vegetables
print(fruits_and_vegetables)

del tp2