# Lesson content
# In real AI projects, raw text often needs to be cleaned, processed, analyzed, and transformed before it can be used by an AI model.

# In this assignment, you will build an interactive Python program that performs basic text analysis without using any external libraries or AI models.

# Your goal is to combine everything you have learned throughout the Python Fundamentals module into one complete, functional application.


# Part 1 — User Interaction
# Your program should:

# Display a welcome message.
# Ask the user to enter their name.
# Ask the user to enter a sentence or paragraph for analysis.
# Make sure the entered text is not empty. If it is empty, ask the user to enter it again.
# Store the original text for later use.


print("Welcome to the text analysis and detection keyword tool!") # Display the welcome message

user_name = input("Please enter your name: ")

if (user_name.strip() == ''):
    print("Sorry you didn't enter your name.")
    exit()
else:
    print(f"Welcome {user_name.capitalize()} to the text analysis and keyword detection tool!")
    
sentence = input("Please enter a sentence or paragraph to start analysis: ")

accepted_sentence = ''

if (sentence.strip() == ''): # checking empty sentences
    print("ERROR!")
    print("This is an empty message. Please enter a sentence.")
else:
    print("Great sentence!")
    accepted_sentence = sentence # store the accepted sentence after checking it in a new variable
    

# Part 2 — Text Preprocessing
# Before analyzing the text, you need to clean it.

# Create a function called preprocess_text(text) that:

# Removes unnecessary leading and trailing spaces.
# Converts all characters to lowercase.
# Replaces common punctuation marks with spaces.
# Splits the cleaned text into individual words.
# Returns a list of words.


def preprocess_text(text):
    text = text.strip() #  Removes unnecessary leading and trailing spaces.
    text = text.lower() # Converts all characters to lowercase.
    
    punctuation = [
    '.', ',', '?', '!', ':', ';', '-', '–', '—', '...',
    '"', "'", '(', ')', '[', ']', '{', '}', '/', '\\',
    '&', '*', '#', '~', '@', '%', '^', '_', '+', '=',
    '<', '>', '|', '`', '$'
]
    
    for char in punctuation: 
       text = text.replace(char, '') # Replaces common punctuation marks with spaces.

    splitted_clean_text = text.split()
    
    return splitted_clean_text # Returns a list of words.


text = 'Hello! I love Python, and I love AI.'
processed_text = preprocess_text(text)
print(f"The text after being processed has became: {processed_text}")
