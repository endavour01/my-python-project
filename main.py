# Python script to calculate the area of a rectangle

# Set the dimensions of the rectangle
from random import choice


length = 10
width = 5

# Calculate the area
area = length * width

# Print the area of the rectangle
print("The area of the rectangle is:", area)

# Python script to display information about a person

# Set the personal details
name = "Endeavour"
age = 21
is_student = True

# Print the details
print("Name:", name)
print("Age:", age)
print("Is student:", is_student)

# Python script to check voting eligibility

# Set the age
age = 18

# Check if the person is eligible to vote
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

# Python script to check if a number is even or odd

# Prompt the user to enter a number
number = int(input("Enter a number: "))

# Use modulus operator to determine if the number is even or odd
if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")

# Python script to demonstrate a for loop
# This for loop will repeat 5 times

for i in range(5):
# Print the current loop number, starting at 1
    print("This is loop number", i + 1)

# Python script to print numbers from 1 to 10 using a for loop

for i in range(1, 11):
    print(i)

# Python script to calculate and print the sum of numbers from 1 to 10

# Initialize a variable to store the sum
total_sum = 0

# Use a for loop to go through each number from 1 to 10
for i in range(1, 11):
    # Add the current number to the total sum
    total_sum += i

# Print the total sum after the loop is finished
print("The sum of numbers from 1 to 10 is:", total_sum)

# Python script to calculate and print the sum of numbers from 1 to 10

# Initialize a variable to store the sum
total_sum = 0

# Use a for loop to go through each number from 1 to 10
for i in range(1, 11):
    # Add the current number to the total sum
    total_sum += i

# Print the total sum after the loop is finished
print("The sum of numbers from 1 to 10 is:", total_sum)

# Define the function 'greet' using the 'def' keyword
def greet():
    # Print a welcome message
    print("Hello! Welcome to the program.")

# Call the greet function to execute it
greet()

# Define a function 'greet_user' that takes one parameter, 'name'
def greet_user(name):
    # Print a personalized welcome message using the parameter
    print(f"Hello, {name}! Welcome to the program.")

# Call the greet_user function with the name 'Alex'
greet_user("Endeavour")

# Define a function 'add_numbers' that takes two parameters, 'a' and 'b'
def add_numbers(a, b):
    # Return the sum of the parameters
    return a + b

# Call the add_numbers function with 3 and 5 as arguments
result = add_numbers(3, 5)

# Print the result of the addition
print("The sum is:", result)

# Define a function 'calculate_area' that takes two parameters, 'length' and 'width'
def calculate_area(length, width):
    # Calculate the area and store it in a local variable 'area'
    area = length * width
    # Return the calculated area to the caller
    return area

# Call the calculate_area function and print the result
print(calculate_area(10, 5))  # This will print the area of a rectangle with length 10 and width 5
print(area)

# Define a function to convert Fahrenheit to Celsius 
def fahrenheit_to_celsius(fahrenheit): 
    return (fahrenheit - 32) * 5 / 9 

# Define a function to convert Celsius to Fahrenheit 
def celsius_to_fahrenheit(celsius): 

    return celsius * 9 / 5 + 32 

# Main loop for the program while True: 
# Print the menu options print("\nTemperature Conversion Menu") print("1. Fahrenheit to Celsius") 
print("2. Celsius to Fahrenheit") 
print("3. Exit")

 # Prompt the user for their choice choice = int(input("Enter your choice (1/2/3): "))

 # Handle the user's choice 
while True:
    choice = int(input("Enter choice (1, 2, 3): "))
    
    # Handle the user's choice 
    if choice == 1:
        fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        celsius = fahrenheit_to_celsius(fahrenheit)
        print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")
    elif choice == 2:
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = celsius_to_fahrenheit(celsius)
        print(f"{celsius}°C is equal to {fahrenheit:.2f}°F")
    elif choice == 3:
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")


