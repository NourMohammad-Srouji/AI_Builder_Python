fruits = ["apple", "banana", "cherry", "date"]

for fruit in fruits:
    if fruit == "banana":
        continue # skip the rest of the code inside the loop for this iteration
    print(fruit)
    
for x in 'banana':
    print(x)
    
for i in range(5): # range() function generates a sequence of numbers from 0 to 4
    print(i)
    
# nested for loop
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]
for x in adj:
    for y in fruits:
        print(x, y)
        
#list comprehension with nested for loops
new_list = [x + ',' + y for x in adj for y in fruits] # create a new list with all combinations of adj and fruits
print(new_list) # ['red', 'red', 'red', 'big', 'big', 'big', 'tasty', 'tasty', 'tasty'] 

#list comprehension with if statement
list1 = [fruit for fruit in fruits if fruit != "banana"] # create a new list with all fruits except banana
print(list1) # ['apple', 'cherry', 'date']

#list comprehension with if and else statements
list2 = [fruit if fruit != "banana" else "orange" for fruit in fruits] # create a new list with all fruits except banana, replaced with orange
print(list2) # ['apple', 'orange', 'cherry', 'date']

# Without List Comprehension
new_list = []
for fruit in fruits:
    if fruit != "banana":
        new_list.append(fruit)
print(new_list) # ['apple', 'cherry', 'date']


# List comprehension with nested for loops and if statement
new_list = [x + ',' + y for x in adj for y in fruits if y != "banana"] # create a new list with all combinations of adj and fruits except banana
print(new_list) # ['red,apple', 'red,cherry', 'red,date',

# Range in list Comprehension:
even_list = [i for i in range(10) if i % 2 == 0]
print(even_list) # [0, 2, 4, 6, 8] 

# Range in List Comprehension:
range_lsit = [i for i in range(10) if i <= 5]
print(range_lsit) # [0, 1, 2, 3,