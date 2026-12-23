text = "hello python"

print(text.upper()) # HELLO PYTHON
print(text.lower()) # hello python
print(text.capitalize()) # Hello python - Capitalize the first letter ONLY
print(text.title()) # Hello Python - Capitalize each first letter for each word
print(text.swapcase()) # HELLO PYTHON  swaps capital characters to lower and lower to capital

text = "    Hello World     "

print(text.strip()) # "Hello World"
print(text.lstrip()) # "Hello World     "
print(text.rstrip()) # "    Hello World"

print(text.replace("World", "NourMohammad"))

phone="70-234-567"
print(phone.replace('-', ' '))

print(text)
print(text.find("world")) # -1 char or str not founded 

text.replace('World', "NourMohammad") 
print(text)
print(text.find('NourMohammad')) # -1 not relplaced in memory

text = text.replace('World', "NourMohammad") # reassigning the variable 
print(text)
print(text.find('NourMohammad')) # the index of N is 10 (if the checked str occurs twice ONLY the first index of first occurrencde will be returned)
# returns the index of the FIRST OCCURRENCE of the searched char or str if found 
# else it returns -1 if not founded 

# print(text.index("World")) # (ValueError: substring not found) -  not founded bcz reassignment of variable

print(text.index('NourMohammad')) # first occurrence at index 9 - returns the index of the searched char or substring

fruit = "banana"
print(fruit.count('a'))
print(fruit.count('n'))

sentence = "Python Machine Learning"
print(sentence.split())

words = ['I', 'love', 'AI']
print('-'.join(words))

value = 'NourMohammad'
print(value.isalpha()) # True contains ONLY Alphabetical letters
print(value.isdigit()) # False (True if ONLY contains digit numbers)
print(value.endswith('.pdf')) # True if ends with the specific char

nb = 'hello123'
print(nb.isalnum()) # True if contains alphabetics and digits

space = 'Hi Bill'
print(space.isspace()) # True if the string is empty whitespace 

space = '   '
print(space.isspace()) # True bcz is empty string

sent = "Artificial Intelligence"
print("Intelligence" in sent) # True if char/substring in string
print("INtelligence" not in sent) # True if char/substring not in string

# Escape Characters 

print("Hello\nWorld") #new line
print("Hello\tWorld") # tab space
print("Hello\"World") # Hello " World
print('Hello\'World') # Hello ' World
print("Hello\\World") # Hello\World Note:(We use \ BackSlash when working and indicating paths)

# nb[0] = 'H' # This will raise an Error because strings are immutable

print(nb[0].upper() + nb[1:])  
nb = nb[0].upper() + nb[1:] # This creates a new string with the first character replaced
print(nb)