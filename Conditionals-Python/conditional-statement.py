# a == b # equality operator
# a != b # not equal operator
# a > b # greater than operator
# a < b # less than operator
# a >= b # greater than or equal to operator
# a <= b # less than or equal to operator


# if condition is True then execute the block of code:
    #execute this block of code
    
a = 10
b = 20

if a > b:
    print("a is greater than b")
elif a < b:
    print("a is less than b")
else:
    print("a is equal to b")
    
    
x = 41 

if x > 10:
    print("x is greater than 10")
    if x > 20:
        print("x is also greater than 20")
        if x > 30:
            print("x is also greater than 30")
            if x > 40:
                print("x is also greater than 40")
else:
    print("x is less than or equal to 10")
    
age = 25
has_license = True

if age >= 18:
    if has_license:
        print("You are allowed to drive.")
    else:
        print("You need a license to drive.")
else:
    print("You are not old enough to drive.")
    
if age >= 18 and has_license:
    print("You are allowed to drive.")