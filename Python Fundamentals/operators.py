x = 10
y = 5
result = x + y
print(result)

# operand, operator, operand
# expression: 10 + 5
print(result)

# Arithmetic Operators 
# +, -, /, //, *, **, %

print("Addition:", x+y)
print("Subtraction:", x-y)
print("Multiplication:", x*y)
print("Division", x/y)
print("Modulus: ", x%y)
print("Exponent", x**y)
print("Floor Division:", x//y)


print(10/3) # Division
print(10//3) # Floor Division

print(-10/3)
print(-10//3) # Output: -3.33333 -> floor Division: -4 (least whole integer)
print(int(-10/3)) # (-10/3) = -3.33333 -> int(-3.3333333) = -3 

even_nb = 8
odd_nb = 7
remainder_even_nb = even_nb % 2
remainder_odd_nb = odd_nb % 2

print("Even Remainder: ", remainder_even_nb) # Even Remainder: 0
print("Odd Remainder: ", remainder_odd_nb) # Odd remainder: 1

#Example 1:

result = 2 + 3 * 4 # 12 + 2 = 14
print(result)

# example 2:
result = (2+3) * 4 # 20
print(result)

#example 3:
result = 2 + 3 * 4 ** 2 #50
print(result)

#example 4:
print(20/ 5 * 2) # 8.0
print(10 - 3 + 2) # #9
print(2 ** 3 ** 2) # 2 ** 9 -> 512