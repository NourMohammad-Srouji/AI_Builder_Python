# Sets: unchangeable, unordered collections of unique elements (no duoplicates allowed)

set1 = {1, 2, 3, 4, 5}
print(type(set1)) # <class 'set'>
print(len(set1)) # 5
print(set1) # {1, 2, 3, 4, 5}

# Add an item to the set using add() method
set1.add(6)
print(set1) # {1, 2, 3, 4, 5

fruit_set = {"banana", "apple", "orange", "kiwi"}
set1.update(fruit_set) # add multiple items to the set using update() method
print(set1) # {1, 2, 3, 4, 5, 'banana', 'apple', 'orange', 'kiwi'}

#Remove an item from the set using remove() method
set1.remove('banana')
print(set1) # {1, 2, 3, 4, 5, 'apple', 'orange', 'kiwi'}

#Remove an item from the set using discard() method
set1.discard('kiwi')
print(set1) # {1, 2, 3, 4, 5

#Difference between remove() and discard() methods is that remove() will raise an error if the item is not found in the set, while discard() will not raise an error.
#Example:
set1.remove('grape') # This will raise an error because 'grape' is not in the set
set1.discard('grape') # This will not raise an error
print(set1) # {1, 2, 3, 4, 5, 'apple', 'orange'}

#Clear all items from the set using clear() method
set1.clear()
print(set1) # set() 

#pop an item from the set using pop() method
set1 = {1, 2, 3, 4, 5}
popped_item = set1.pop() # pop() method removes and returns an arbitrary item from the set
print(popped_item) # 1 (or any other item from the set)
print(set1) # {2, 3, 4, 5} (or any other items from the set)

#delete the entire set using del keyword
del set1    
#undefined variable error will be raised if we try to access set1 after deleting it