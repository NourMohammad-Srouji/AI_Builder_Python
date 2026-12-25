print("Welcome to the Python Chatbot!")

user_message = input("You: ").strip().lower()  # Get user input and remove leading/trailing whitespace
# user_messgae = user_message.strip()  # Remove leading and trailing whitespace from the user message
# user_message = user_message.lower()  # Convert the user message to lowercase for easier matching
print("You said:", user_message.strip())

# Super Fixed questions and answers (No analysis or AI involved)

# if (user_message == "hello" or user_message == "hi"):
#     print("Chatbot: Hello! How can I assist you today?")
# elif (user_message == "how are you" or user_message == "how are you?"):
#     print("Chatbot: I'm just a program, but I'm doing great! How about you?")
# elif (user_message == 'bye' or user_message == 'goodbye'):
#     print("Chatbot: Goodbye! Have a great day!")
# else:   
#     print("Chatbot: I'm sorry, I didn't understand that. Can you please rephrase?")

# Some flexible questions and answers (No analysis or AI involved)

if "hello" in user_message or "hi" in user_message:
    print("Chatbot: Hello! How can I assist you today?")
elif "how are you" in user_message:
    print("Chatbot: I'm just a program, but I'm doing great! How about you?")
elif "python" in user_message:
    print("Chatbot: Python is a versatile programming language.")
elif "ai" in user_message or "artificial intelligence" in user_message:
    print("Chatbot: AI stands for Artificial Intelligence, which is the simulation of human intelligence in machines.")
elif "bye" in user_message or "goodbye" in user_message:
    print("Chatbot: Goodbye! Have a great day!")
else:
    print("Chatbot: I'm sorry, I didn't understand that. Can you please rephrase?")
    
    
sentence = 'What is AI?'
sentence = sentence.replace("?", '')  # Replace the question mark with a space
words = sentence.lower().split()  # Split the sentence into words
print(words)  # Print the list of words
print("ai" in words)  # Check if "ai" is in the list of words



responses = {
    "hello": "Hello! How can I assist you today?",
    "hi": "Hi there! What can I do for you?",
    "how are you": "I'm just a program, but I'm doing great! How about you?",
    "python": "Python is a versatile programming language.",
    "ai": "AI stands for Artificial Intelligence, which is the simulation of human intelligence in machines.",
    "artificial intelligence": "Artificial Intelligence is the simulation of human intelligence in machines.",
    "bye": "Goodbye! Have a great day!",
    "goodbye": "Goodbye! Have a great day!" 
}

default_response = "I'm sorry, I didn't understand that. Can you please rephrase?"

for keyword in responses:
    if keyword in user_message:
        print("Chatbot:", responses[keyword])
        break
else:
    print("Chatbot:", default_response)