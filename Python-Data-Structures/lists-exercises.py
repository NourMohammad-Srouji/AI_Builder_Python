mylist = [1, 2, 3, 4, 4]
print(type(mylist))

print(f"First Element {mylist[0]}") #accessing first element 
print(len(mylist)) # length of the list (nb of items in the list)

# add item to the list
mylist.append(10)
print(mylist)

fruit_list = ["banana", "apple", "orange"]
fruit_list.append('grape')
print(fruit_list)

# remove the first occurrence of the item from the list
mylist.remove(4)
print(mylist)

# remove the last item from the list 
mylist.pop()
print(mylist)

# remove at specific index
mylist.pop(2)
print(mylist)

# delete item from the list using del keyword
del mylist[0]
print(mylist)

# delete the entire list
del fruit_list 
#print(fruit_list) # this will raise an error because fruit_list is deleted
# NameError: name 'fruit_list' is not defined

# or delete the entire list using clear method
fruit_list  = ["banana", "apple", "orange"]
fruit_list.clear()
print(fruit_list)

fruit_list = ["banana", "apple", "orange"]
# or delete the enteire list using assigning an empty list to the variable
fruit_list = []
print(fruit_list)

fruit_list = ["banana", "apple", "orange"]
mylist.extend(fruit_list) # extend the list by adding all items from another list
print(mylist)

#list comprehension
new_list = []

fruit_list = ["banana", "apple", "orange", 'kiwi']

for x in fruit_list:
    if 'a' in x:    
        new_list.append(x.upper())
print(new_list)

new_list = [x.upper() for x in fruit_list if 'a' in x] # list comprehension
print(new_list)

# Range function to create a list of numbers
ranging_list = [x for x in range(11)] # create a list of numbers from 0 to 10
print(ranging_list)

print(ranging_list[0:5]) # slicing the list from index 0 to 4
print(ranging_list[5:]) # slicing the list from index 5 to the end
print(ranging_list[:]) # slicing the list from index 0 to the end