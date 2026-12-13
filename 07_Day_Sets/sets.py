# Set is a collection of items

st = set()
st = {'item1', 'item2', 'item3', 'item4'}

fruits = {'banana', 'orange', 'mango', 'lemon'}

print(len(st))
print(len(fruits))

print("Does set contain item3", 'item3' in st)
print("Does fruits contain mango", 'mango' in fruits)

#adding an item
st.add("item5")
print(st)

#adding multiple items
st.update(['item6, item7'])
print(st)

vegetables = ('tomato', 'potato', 'cabbage', 'onion', 'carrot')
fruits.update(vegetables)
print(fruits)

#remove a n item
st.remove('item5')
print(st)

#remobe a random item
removed_item = st.pop
print(removed_item)
print(st)

#clear an entire set
st.clear()
print(st)

#deleting a set
del fruits
# print(fruits) #should give an error

#converting list to set
lst=['item1', 'item2', 'item3', 'item4']
st=set(lst)

fruits = ['banana', 'orange', 'mango', 'lemon', 'orange', 'banana']
print("list of fruits", fruits)
fruits = set(fruits)
print("set of fruits", fruits)

#Joining sets
st1={'item1', 'item2', 'item3', 'item4'}
st2={'item5', 'item6', 'item7'}
st3 = st1.union(st2)
print(st3)

#intersection
veg1={'tomato', 'onion', 'carrots'}
veg2={'tomato', 'beets'}
print(veg1.intersection(veg2))

# Subset and superset
st1={'item1', 'item2', 'item3', 'item4'}
st2={'item2', 'item3'}
print(st2.issubset(st1))
print(st1.issuperset(st2))

#Difference between two sets
print("difference")
print(st2.difference(st1))
print(st1.difference(st2))

python = {'p','y', 't', 'h','o','n'}
dragon = {'d','r','a','g','o','n'}
print(python.difference(dragon))
print(dragon.difference(python))

#Finding symmetric difference
# It returns the symmetric difference between two sets. 
# It means that it returns a set that contains all items from both sets, 
# except items that are present in both sets, mathematically: (A\B) ∪ (B\A)

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
print("symmettric difference")
print(st2.symmetric_difference(st1))
print(st1.symmetric_difference(st2))

whole_numbers={0,1,2,3,4,5,6,7,8,9,10}
some_numbers={1,2,3,4,5}
print(whole_numbers.symmetric_difference(some_numbers))

print(python.symmetric_difference(dragon))
print(dragon.symmetric_difference(python))

print("Symmetric difference update")
print(python.symmetric_difference_update(dragon))

#Disjoint sets
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
print(st2.isdisjoint(st1))

odd_num={1,3,5,7,9}
even_num={2,4,6,8,10}
print(odd_num.isdisjoint(even_num))

print(python.isdisjoint(dragon))
