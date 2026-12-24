# Lambda Function syntax in Python
# lambda arguments: expression
my_lambda = lambda x: x + 10 # creats a lambda function that adds 10 to the input x
print(my_lambda(5)) # calling the lambda function with argument 5, output will be 15


x = lambda a, b: a * b # creates a lambda function that multiplies two inputs a and b
print(x(5, 6)) # calling the lambda function with arguments 5 and 6, output will be 30

def my_function(n):
    return lambda a: a * n # returns a lambda function that multiplies input a by n 

my_doubler = my_function(2) # creates a lambda function that doubles the input
print(my_doubler(11)) # calling the lambda function with argument 11, output

words = ["apple", "banana", "cherry", "date"]
# using lambda function with filter() to filter words that start with 'b'
filtered_words = list(filter(lambda word: word.startswith('b'), words))
print(filtered_words) # ['banana']

words = ["apple", "banana", "cherry", "date"]
# using lambda function with map() to convert all words to uppercase
uppercased_words = list(map(lambda word: word.upper(), words))
print(uppercased_words) # ['APPLE', 'BANANA', 'CHERRY', 'DATE']

# using lambda function with reduce() to calculate the product of a list of numbers
from functools import reduce
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(product) # 120        

# using lambda function with sorted() to sort a list of tuples based on the second element
tuples = [(1, 'one'), (3, 'three'), (2, 'two')]
sorted_tuples = sorted(tuples, key=lambda x: x[1])
print(sorted_tuples) # [(1, 'one'), (3, 'three'), (2, 'two')]   

# using lambda function to sort list of strimgs based on their length
strings = ["apple", "banana", "cherry", "date"]
sorted_strings = sorted(strings, key=lambda x: len(x))
print(sorted_strings) # ['date', 'apple', 'banana', 'cherry']

# using lambda function to sort list of strings based on their last character
strings = ["apple", "banana", "cherry", "date"]
sorted_strings = sorted(strings, key=lambda word:word[-1])
print(sorted_strings) # ['banana', 'date', 'apple', 'cherry']

# using reverse parameter to sort list of strings in descending order based on their last character
strings = ["apple", "banana", "cherry", "date"]
sorted_strings = sorted(strings, key=lambda word:word[-1], reverse=True)
print(sorted_strings) # ['cherry', 'apple', 'date', 'banana']   
