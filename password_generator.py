import random

num_password = int(input("How many passwords do you want? "))
length = int(input("How many characters should the password have? "))
symbols = input("Do you want to include symbols? (Yes/No)").lower()
numbers = input("Do you want to include numbers? (Yes/No)").lower()

characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

if numbers == "yes":
    characters += "0123456789"

if symbols == "yes":
    characters += "!@#$%^&*"




for i in range(num_password):
  password = ""
  for i in range(length):
    random_character = random.choice(characters)
    password += random_character


  print("You're random generated password is: " , password)