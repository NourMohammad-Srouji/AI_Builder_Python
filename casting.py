age = '22'

print(age)
print(type(age))

age = int(age)
print(type(age))

price = '50'
quantity = 3

total = price * quantity # Repition 

print(total)

total = int(price) * quantity
print(total)

#types of casting, conversions

#implicit - Converted Automatically By Python 

number = 5+5.5
print(number)
print(type(number))

#Explicit Converted Manuallly
number = float(5)
print(type(number))

x = '10'
y = 5

result = int(x)+ y # Without Explicit Conversion we will face ERROR becuse string cannnot be add to integer number 
print(result)


value = str(10)
print(type(value))

print(int(9.9))
print(int(-5.98))

print(int(True))
print(int(False))

print(bool(0))
print(bool(1))
print(bool(10))
print(bool(0.05))


print(bool(''))
print(bool('Hello'))

number = '25'
int(number) # not saved or updated by the interpreter because it is not saved to the created variable 
print(type(number))

number = int(number) # Now it is updated and saved to the variable we need to track (Reassignment of variables)
print(type(number))

# sentence = int("Hello"). # ValueError canot convert type str to int
# print(sentence)
# print(type(sentence))


decimal_number = int('10.5')  # Cannot convert type str to int
print(decimal_number)
print(type(decimal_number))


decimal = "10.5"
decimal = float(decimal)
decimal = int(decimal)
print(decimal)
print(type(decimal))

# Write it in one line

decimal = int(float(decimal))
print(decimal)
print(type(decimal))