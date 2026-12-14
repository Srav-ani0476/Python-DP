# Typecasting is the process of converting a variable from one data type to another data type. like str(),float(),bool(),int().

name = "Shravani Rathanpalke"
age = 22
gpa = 7.6
is_student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

gpa = int(gpa)
print(gpa)

age = str(age)
age+="1"
print(age)


name="sravani"
age=22
city="hyderabad"
height=5.1
is_student=True
print("Name:",name, "->", type(name))
print("Age:",age, "->", type(age))
print("City:",city, "->", type(city))
print("Height:",height, "->", type(height))
print("Is Student:",is_student, "->", type(is_student))


name=input("Enter your name:")
birth_year=int(input("Enter your Birth year:"))
cur_year=2026
age=cur_year-birth_year
print(f"Hello {name}, tu {cur_year} mein {age} saal ki hogi.")

print("5" + 3)