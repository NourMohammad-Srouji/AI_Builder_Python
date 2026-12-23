# Dictionary: Ordered, Changeable, do not allow duplicates
# Dictionaries are unordered, changeable, and indexed collections in Python. They hold key-value pairs
# Dictionaries are defined using curly braces `{}`.
#Duplicates in Dictionary are overwritten, meaning if you define a key multiple times, the last value will be used.

my_dict = {
    "Name": "John", 
    "Age": 30, 
    "City": "New York"
}

print(type(my_dict)) # <class 'dict'>
print(my_dict["Name"]) # accessing the value of the key "Name"
print(len(my_dict)) # length of the dictionary (number of key-value pairs)

new_dict = {
    "Name": "John", 
    "Age": 30, 
    "City": "New York",
    "colors": ["red", "green", "blue"], # list as a value
}

print(new_dict) # accessing the value of the key "colors"

new_dict["Name"] = "Jane"# changing the value of the key "Age"
print(new_dict)

new_dict.update({"Age": 35, "Name": "Alice", "City": "Los Angeles"}) # changing the value of the key "Age" using update() method
print(new_dict)

new_dict.update({"City": "Beirut"}) # changing the value of the key "City" using update() method
print(new_dict)