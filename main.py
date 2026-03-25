# Task: Create a simple checkout program for a supermarket using ONLY what you learned in class
# Skills to use:
# print() statements
# variables
# input() for user input
# Ask for customer information:
# Customer name e.g. John
# Favourite product e.g. Rice
# 2. Create these variables:
# customer_name = "John"
# favourite_product = "Rice"
# 3. Print a personalized welcome message:
# Hello Tunde
# Your favourite product: Rice
# Have a great shopping experience!

customer_name = input("please enter your name: ")
favourite_product = input("please enter your favourite product:")

print("Hello " + customer_name)
print("Your favourite product is  " + favourite_product)
print("Have a great shopping experience!")

result = 10 + 5
print("The result is " + str(result))

name = "Abdullah"
print(f"Hi there, {name}!")
print(f"At exactly 6:00 am, {name} went out to get a cup of tea. {name} began his usual morning routine and was seated for breakfast by 7:00 am. ")

result = 4 + 4
print(type(result))


age =input("enter your age = " )
age = int(age)
if age >= 18:
    print("You are old enough to vote")
else:
    print("You are not old enough to vote")

food =input("classes of food = ")
if food == "carbohydrate":
    print("You are consuming energy giving food")
else:
    print("You are not consuming energy giving food")

customer_name = input("please enter your name: ")
University_attended = input("please enter your University attended: ")
Programme_of_study = input("please enter your programme of study : ")
Level = input("please enter your Level : ")
print(f"My name is {customer_name}. Am a student of {University_attended} where am studying {Programme_of_study}."
      f"Am currently in {Level} and am looking forward to complete my programme in the next 2 years. Thank you! ")