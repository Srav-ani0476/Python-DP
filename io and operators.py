# input(): The input() function is used to accept data from the user during program execution.

name=input("Enter your name:")
print(name)

# output / print(): The print() function is used to display information or output on the screen.

name="shravani"
print(name)

# Input and Output Together

name=input("Enter your name:")
print(f"Hello,{name}!")

#f-String :An f-string (formatted string literal) is a feature in Python that allows us to insert variables and expressions directly inside a string using curly braces {}. It makes string formatting easier, cleaner and more readable.
# Syntax: f"Your message {variable}"
# we have another way to write the same thing: 
name="sravani"
age=21
course="Python"
print("My Name is",name,"and I am",age,"years old","and I am learing",course)

# Another Way to write.

print("My name is" +name+ "and I am" +str(age)+ "Years old.","and I am learing" +course+ ".")

# Arithmetic Operators

num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
num3=int(input("Enter the third number:"))
result=num1+num2+num3
print(f"The Sum of Three Numbers is {result}.")

monthly_salary=int(input("Enter your monthly salary:"))
monthly_expenses=int(input("Enter your monthly expenses:"))
remaining_amount=monthly_salary-monthly_expenses
print(f"Your Remaining Amount is {remaining_amount}.")

price=int(input("Enter the price of one notebook:"))
quantity=int(input("Enter the number of notebooks purchased:"))
total_cost=price*quantity
print(f"The Total cost of the notebooks is {total_cost}.")

# In Python, the / operator always returns a float (a decimal number), even when the answer is a whole number.
total_marks=int(input("Enter your total marks:"))
total_subjects=int(input("Enter the total number of subjects:"))
avg_marks=total_marks/total_subjects
print(f"Your Average Marks is {avg_marks}.")

# Floor Division: Floor division (//) is an arithmetic operator in Python that divides one number by another and returns the quotient rounded down to the nearest whole number.

total_choclates=int(input("Enter the total number of chocolates:"))
students=int(input("Enter the total number of students:"))
choclates_per_student=total_choclates//students
print(f"the number of chocolates each student will get is {choclates_per_student}.")

# Modulus Operator: The modulus operator (%) is an arithmetic operator in Python used to find the remainder after division.
number=int(input("Enter the number:"))
result1=number%2==0
print(f"Is the number even?: {result1}")
result2=number%2!=0
print(f"Is the number odd?: {result2}")

# Exponentiation Operator: The exponentiation operator (**) is an arithmetic operator in Python used to raise a number to the power of another number.
number=int(input("Enter the number:"))
power=int(input("Enter the power:"))
result=number**power
print(f"The result of {number} raised to the power of {power} is {result}.")