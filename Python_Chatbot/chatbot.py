# # while True:
# #     user_input = input("You: ")
    
# exit_command = ["exit", "quit", "bye", "goodbye"]
    
# #     if user_input.lower() in exit_command:
# #         print("Chatbot: Goodbye!")
# #         break
   
# default_response = "I'm sorry, I didn't understand that. Can you please rephrase?"
   
# #     words = user_input.lower().split()
    
# responses = {
#     "hello": "Hello! How can I assist you today?",
#     "hi": "Hi there! What can I do for you?",
#     "how are you": "I'm just a program, but I'm doing great! How about you?",
#     "python": "Python is a versatile programming language.",        
#     "ai": "AI stands for Artificial Intelligence, which is the simulation of human intelligence in machines.",
#     "artificial intelligence": "Artificial Intelligence is the simulation of human intelligence in machines.",
#     "thank you": "You're welcome!",
#     "course": "Start learning Python with our comprehensive course.",
#     "bye": "Goodbye! Have a great day!",
#     "goodbye": "Goodbye! Have a great day!"
# }
    
#     # for keyword in responses:
#     #     if keyword in words:
#     #         print("Chatbot:", responses[keyword])
#     #         break
#     # else:
#     #     print("Chatbot:", default_response)
        
# history = {}

# def preprocess_text(text):
#     text = text.strip().lower()
    
#     punctuation = ['!', '?', '.', ',', ';', ':', '-', '_', '(', ')', '[', ']', '{', '}', '"', "'"]
#     for char in punctuation:
#         text = text.replace(char, '')
    
#     words = text.split()
#     return words

# # print(preprocess_text("Hello! How are you?"))  # Output: ['hello', 'how', 'are', 'you']

# def get_response(words, responses):
#     for keyword in responses:
#         if keyword in words:
#             return f"Chatbot: {responses[keyword]}"
#         else:
#             return f"Chatbot: {default_response}"

# # print(get_response(preprocess_text("Hello! How are you?"), responses))  # Output: Chatbot: Hello! How can I assist you today?

# def run_chatbot(responses):
#     # user_input = input("You: ")
#     exit_command = ["exit", "quit", "bye", "goodbye"]
#     print("Welcome to the Chatbot!")
#     print("Type 'exit', 'quit', 'bye', or 'goodbye' to end the conversation.")
    
#     # if user_input in exit_command:
#     #     print("Chatbot: Goodbye!")
#     #     return

#     while True:
#         user_message = input("You: ")
#         words = preprocess_text(user_message)
        
#         if "".join(words) in exit_command:
#             print("Chatbot: Goodbye!, Have a great Day!")
#             break
        
#         if user_message in exit_command:
#             print("Chatbot: Goodbye!")
#             break
        
#         response = get_response(words, responses)
#         print("Chatbot:",response)
#         history[user_message] = response
#         run_chatbot(responses)
        
# run_chatbot(responses)
# print("Chatabot History:")
# print(history)


# while True:
#     user_message = input("You: ").strip().lower()
    
#     exit_command = ["exit", "quit", "bye", "goodbye"]
#     if user_message in exit_command:
#         print("Chatbot: Goodbye! Have a great day!")
#         break
    
#     default_response = "I'm sorry, I didn't understand that. Can you please rephrase?"
#     responses = {
#         "hello": "Hello! How can I assist you today?",
#         "hi": "Hi there! What can I do for you?",
#         "how are you": "I'm just a program, but I'm doing great! How about you?",
#         "python": "Python is a versatile programming language.",        
#         "ai": "AI stands for Artificial Intelligence, which is the simulation of human intelligence in machines.",
#         "artificial intelligence": "Artificial Intelligence is the simulation of human intelligence in machines.",
#         "thank you": "You're welcome!",
#         "course": "Start learning Python with our comprehensive course.",
#         "bye": "Goodbye! Have a great day!",
#         "goodbye": "Goodbye! Have a great day!"
#     }
        
#     words = user_message.split()
    
#     for keyword in responses:
#         if keyword in words:
#             print("Chatbot:", responses[keyword])
#             break
#         else:
#             print("Chatbot:", default_response)

default_response = "I'm sorry, I didn't understand that. Can you please rephrase?"
responses = {
    "hello": "Hello! How can I assist you today?",
    "hi": "Hi there! What can I do for you?",
    "how are you": "I'm just a program, but I'm doing great! How about you?",
    "python": "Python is a versatile programming language.",        
    "ai": "AI stands for Artificial Intelligence, which is the simulation of human intelligence in machines.",
    "artificial intelligence": "Artificial Intelligence is the simulation of human intelligence in machines.",
    "thank you": "You're welcome!",
    "course": "Start learning Python with our comprehensive course.",
    # "bye": "Goodbye! Have a great day!",
    # "goodbye": "Goodbye! Have a great day!"
}

history = {}

def preprocess_text(text):
    text = text.strip().lower()
    
    punctuation = ['!', '?', '.', ',', ';', ':', '-', '_', '(', ')', '[', ']', '{', '}', '"', "'"]
    
    for char in punctuation:
        text = text.replace(char, '')

    words = text.split()
    print(words)
    return words

# print(preprocess_text("helllloooo????"))

def get_response(words, responses):
    for keyword in responses:
        if keyword.replace(' ', '-') in '-'.join(words):
            return responses[keyword]
    return "Sorry!"

# words = preprocess_text("hello")
# print(get_response(words, "kifak"))

def run_chatbot(responses):
    
    print("Welcome to python Chatbot")
    print("Try exit with: bye, or quit to end the conversation")
    
    exit_commands = ["exit", "quit", "bye", "goodbye"]
    
    while True:
        user_message = input("You: ")
        words = preprocess_text(user_message)
        
        if " ".join(words) in exit_commands:
            print("Chatbot: Goodbye! Have a great day!")
            break
        response = get_response(words, responses)
        
        print("Chatbot: ", response)
        history[user_message] = response
        
run_chatbot(responses)

print(f"The conversation history is:\n{history}")

for chat in history:
    print(f"User_Chat: {chat}:")
    print(f"Chatbot: {history[chat]}")