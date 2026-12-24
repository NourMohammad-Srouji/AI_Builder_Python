def my_function():
    print("Hello from my_function!")
    
my_function() # calling the function to execute the code inside it

tmpe1 = 10
celsius = (tmpe1 - 32) * 5/9
print(f"{tmpe1} degrees Fahrenheit is equal to {celsius} degrees Celsius.")

def temperature_converter(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius  

print(temperature_converter(10)) # calling the function and printing the returned value

# Parameters and Arguments
def greet(name): # name is a parameter
    print(f"Hello, {name}!")

greet("Alice") # calling the function with an argument "Alice"
greet("Bob") # calling the function with an argument "Bob"

# default Parameters
def greet(name="Guest"): # name has a default value of "Guest"
    print(f"Hello, {name}!")    

greet() # calling the function without an argument, will use default value
greet("Charlie") # calling the function with an argument "Charlie"
