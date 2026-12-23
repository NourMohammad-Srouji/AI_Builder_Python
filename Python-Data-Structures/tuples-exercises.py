# Tuples are ordered, allow duplicates and immutable data structures in Python. They can hold a collection of items, which can be of different types. Tuples are defined using parentheses `()`.

my_tuple = (1, 2, 3, 4, 5)
print(type(my_tuple)) # <class 'tuple'>
print(len(my_tuple)) # 5

mixed_tuple = (1, "Hello", 3.14, True)
print(mixed_tuple[1]) # accessing the second element of the tuple
print(type(mixed_tuple[2])) # <class 'float'>
print(mixed_tuple[-1]) # accessing the last element of the tuple
print(type(mixed_tuple)) # <class 'tuple'>

print(mixed_tuple[2:5]) # slicing the tuple from index 2 to 4 (5 is exclusive)
mixed_tuple[0] = 10 # This will raise an error because tuples are immutable