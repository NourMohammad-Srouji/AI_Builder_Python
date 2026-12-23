# python 
# 0123456.  Forward Indexing
#-6-5-4-3-2-1. Backward Indexing

text = "Python"
print(text[0]) # P
print(text[1]) # y
print(text[2]) # t
print(text[3]) # h
print(text[4]) # o
print(text[5]) # n
# print(text[6]) # IndexError: Out of range

# String Slicing 
# string[start:end:step] end is excluded

print(text[0:3]) # Pyt
print(text[0:5:2]) # Pto
print(text[2:3]) # t
print(text[:3]) # Pyt
print(text[2:]) #thon
print(text[::-1]) # nohtyP
print(text[::2]) #Pto # moving 2 steps
print(len(text))

# Concatenation 

first_name = "NourMohammad "
last_name = "Srouji"
full_name = first_name + last_name
print(f"My full name is: {full_name}")

# Repetition 
print("- "*10)
