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


# text = 'Hello! I love Python, and I love AI.'
processed_text = preprocess_text(sentence)
print(f"The text after being processed has became: {processed_text}")


# Part 3 — Text Analysis
# Using the processed text, calculate the following:

# Total number of characters in the original text, including spaces and punctuation.
# Total number of words.
# Number of unique words.
# Number of repeated word occurrences beyond the first occurrence of each word.
# Average word length, rounded to two decimal places.
# Longest word.
# Shortest word.
# Use appropriate data structures and operators to perform these calculations.

# Create a function called analyze_text(original_text, words) that returns all these results in a dictionary.

def analyze_text(original_text, words):
    
    text_info = {}
    final_result = {}
    text_full_length = len(original_text)
    total_number_of_words = len(words)
    total_length_of_words = 0
    
    count_unique_words = 0
    count_non_unique_words = 0
    shortest_word = ''
    longest_word = ''
    shortest_word_length = longest_word_length = len(words[0])
    
    final_result["total number of all characters in the original text"] = text_full_length
    final_result["total number of words"] = total_number_of_words
    
    for word in words:
        word = word.lower()
        text_info[word] =  text_info.get(word, 0) + 1
        total_length_of_words += len(word)
            
    print(text_info) # checking the result before continuing
    
    for key, value in text_info.items():
        print(f"The word {key} is repeated {value} time(s).")
        
        if (len(key) >= longest_word_length):
            longest_word_length = len(key)
            longest_word = key 
            
        if (len(key) <= shortest_word_length):
            shortest_word_length = len(key)
            shortest_word = key 
            
        if (value == 1):
            count_unique_words += 1
        else:
            count_non_unique_words += 1
            final_result[ '"' + key + '"' + ' occurrence beyond first occurrence is'] = value - 1
            print(f"{key} occurs {value -1} time(s) beyond the first occurrence")
    
    average_word_length = float(format(total_length_of_words/total_number_of_words, '.2f'))
    
    final_result["average_word_length"] = average_word_length
    final_result["shortest_word"] = shortest_word
    final_result["longest_word"] = longest_word
    final_result['number of unique words'] = count_unique_words
    final_result["number of repeated words"] = count_non_unique_words
        
    return final_result
    
print(f"The final result of the the entered text is: {analyze_text(sentence, processed_text)}")

# Part 4 — Word Frequency Analysis
# Create a function called word_frequency(words) that:

# Creates a dictionary where each key represents a word.
# Stores the number of occurrences of each word as its value.
# Returns the frequency dictionary.

def word_frequency(words):
    frequency_dict = {}
    
    for word in words:
        frequency_dict[word] = frequency_dict.get(word, 0) + 1
        
    return frequency_dict

frequency_word = word_frequency(processed_text)
most_frequently_occurring_word = max(frequency_word, key=lambda word: frequency_word[word])
frequency_most_frequent_occurring_word = max(frequency_word.values())

duplicate_words = [word for word in frequency_word if frequency_word[word] > 1]

print(f"The most frequently occurring word is: {most_frequently_occurring_word}")
print(f"The frequency of {most_frequently_occurring_word} is: {frequency_most_frequent_occurring_word} times")
print(f"Using a list comprehension. The words that appear more than once are: {duplicate_words}")

