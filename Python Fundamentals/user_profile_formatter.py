username_full_name = input("Enter your full name: ").strip()
user_email = input('Enter your email: ')
user_phone_number = input("Enter your phone number: ")

print("--- User Profile ---")

user_name = username_full_name.split()
formatted_username = '_'.join(user_name)
email_domain = user_email[user_email.find('@'):]
formatted_phone_number = user_phone_number.replace('-', '')
is_phone_number_digits = formatted_phone_number.isdigit()
hidden_phone_number = '....' + formatted_phone_number[-4:]

print(f"Full Name: {username_full_name.title()}")
print(f"Email: {user_email.lower().strip()}")
print(f'Username: {formatted_username.lower()}')
print(f"Email Domain: {email_domain.lower()}")
print(f"Phone Number: {formatted_phone_number}")
print(f"Phone Contains Only Digits: {is_phone_number_digits}")
print(f"Hidden Phone Number: {hidden_phone_number}")