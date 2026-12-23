print('Hello')

name = 'NourMohammad'
age = 21

print('Name is:',name, "and his age is ", age)

# format_string

print(f'Name is: {name}, and his age is, {age}')

name = input('Enter your name: ')
print(f"Hello {name}")
print(type(name))

age = int(input("What is your age?"))
print(f"He / She is {age} old")
print(type(age))

price = float(input("Enter the price of your product: "))
quantity = int(input("Enter the quantity "))

total = price * quantity

print(f"Total is: {total:.2f}")