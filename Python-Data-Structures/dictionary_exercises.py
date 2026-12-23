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

new_dict["Country"] = "USA" # adding a new key-value pair to the dictionary if the key does not exist or changing the value of the key if it exists
print(new_dict)

new_dict["City"] = "London" # changing the value of the key "City" because it already exists in the dictionary
print(new_dict)

new_dict.pop("Age") # removing the key-value pair with the key "Age"
print(new_dict)

del new_dict["Country"] # removing the key-value pair with the key "Country"
print(new_dict)

new_dict.clear() # removing all key-value pairs from the dictionary
print(new_dict) # {}

new_dict.popitem() # removing the last inserted key-value pair from the dictionary
print(new_dict) # {}