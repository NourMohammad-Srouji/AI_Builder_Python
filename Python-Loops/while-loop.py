# while condition is true then execute the block of code:
    # execute this block of code
    
i = 1
while i <= 5:
    print(i)
    if i == 3:
        break # exit the loop when i is equal to 3
    i += 1 # increment i by 1       

# infinite loop
# while True:
    # print("This is an infinite loop") 
    

y = 0
while y < 5:
    y += 1
    if y == 3:
        continue # skip the rest of the code in the loop when y is equal to 3
    print(y) # this will print 1, 2, 4, 5 (3 is skipped)
    
