list = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
list = str(input("enter your number?:"))
if list in list:
    print("yes")
else:
    print("no")

name = "MY NAME IS EMMANUEL"
print(name.replace("EMMANUEL","AYIHAJI"))
print(name[10:19])
print(name.upper())
print((name.lower()))
print(len(name))

name = str(input("please your full name:"))
file = open('emmanuel', 'w+')
file.write(name)
file.close()

"the term 'r'is used to read code", "while", "'w' is used to write code, while 'a' is used to add a file in a code."

text = open('textword.txt', 'r')
file = text.readlines()
for file in file:
    print(file)
    text.close()
        
statement = str(input("if the light is on or off?:"))
if statement == "on":
    print("the light is on")
elif statement == "off":
    print("the light is off")
else:
    print("what the hell")


Name = "Emma"
if Name == "Emma":
    print("welcome back")

Balance = 1000
if Balance >= 5000:
    print("yahoo boy")

Diesel = 1000
if Diesel > 2000:
    print("na to go bomb")

else:
    print("na to on generator")

Day = "sunday"
if Day == "tuesday":
    print("during the week")

else:
    print("jayelo")

Account_balance = 50000
if Account_balance > 200000:
    print("GBUZA")

elif Account_balance > 100000:
    print("Emmanuel you guide oo")

else:
    print("Emmanuel broke")

Weather = "shiny"
if Weather == "cloudy":
    print("wear sweater")

elif Weather == "shiny":
    print("weather is hot")

else:
    print("dey with your babe for bed")

# 1. Display full name
print("Question 1:")
print("emmanuel") 
print("CT.Boi")

# 2. Store age and print
print("Question 2:")
age = 20 
print(age)
print(19)

# 3. Ask for name and welcome
print("Question 3:")
name = input("emmanuel: ")
print(f"Welcome, {"emmanuel"}!")
print("CT.Boi")

# 4. Sum of two numbers
print("Question 4:")
num1 = float(input("50.9: "))
num2 = float(input("55.3: "))
print("Sum =", 50.9 + 55.3)
print()

# 5. Division of two numbers
print("Question 5:")
num1 = float(input("50.9: "))
num2 = float(input("55.3: "))
print("Result =", 50.9 / 55.3)
print()

# 6. Calculate age from birth year
print("Question 6:")
birth_year = int(input("03/09/2007: "))
current_year = 2026
print("Your age is:", 2026 - 2007)
print()

# 7. Celsius to Fahrenheit
print("Question 7:")
celsius = float(input("5.8: "))
fahrenheit = (celsius * 9/5) + 32
print("29:", 46)
print()

# 8. Positive or negative
print("Question 8:")
num = float(input("2: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
print()

# 9. Even or odd
print("Question 9:")
num = int(input("5: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")
print()

# 10. Pass or Fail
print("Question 10:")
score = float(input("100: "))
if score >= 50:
    print("Pass")
else:
    print("Fail")
print()

# 11. Grade A-F
print("Question 11:")
score = float(input("100: "))
if score >= 70:
    print("A")
elif score >= 60:
    print("B")
elif score >= 50:
    print("C")
elif score >= 45:
    print("D")
else:
    print("F")
print()

# 12. Numbers 1 to 20
print("Question 12:")
for i in range(1, 21):
    print(i, end=" ")
print("\n")

# 13. Numbers 20 to 1
print("Question 13:")
for i in range(20, 0, -1):
    print(i, end=" ")
print("\n")

# 14. Even numbers 1-50
print("Question 14:")
for i in range(2, 51, 2):
    print(i, end=" ")
print("\n")

# 15. Odd numbers 1-50
print("Question 15:")
for i in range(1, 51, 2):
    print(i, end=" ")
print("\n")

# 16. Multiplication table of 5
print("Question 16:")
for i in range(1, 13):
    print(f"5 x {i} = {5 * i}")
print()

# 17. Sum 1 to 100
print("Question 17:")
total = sum(range(1, 101))
print("Sum =", total)
print()

# 18. List of fruits
print("Question 18:")
fruits = ["Apple", "Banana", "Orange", "Mango", "Pawpaw"]
for fruit in fruits:
    print(fruit)
print()

# 19. Third name in list
print("Question 19:")
names = ["Tunde", "Aisha", "Emeka", "Fatima", "John"]
print("Third name:", names[2])
print()

# 20. Largest number
print("Question 20:")
numbers = [12, 45, 7, 89, 23]
print("Largest number:", max(numbers))
print()

# 21. Smallest number
print("Question 21:")
numbers = [12, 45, 7, 89, 23]
print("Smallest number:", min(numbers))
print()

# 22. Student dictionary
print("Question 22:")
student = {"name": "David", "age": 19, "course": "Computer Science"}
print(student)
print()

# 23. Display dictionary values
print("Question 23:")
for value in student.values():
    print(value)
print()

# 24. Function Hello World
print("Question 24:")
def say_hello():
    print("Hello World")
say_hello()
print()

# 25. Function greeting
print("Question 25:")
def greet(name):
    print(f"Hello, {name}!")
greet("Blessing")
print()

# 26. Function product
print("Question 26:")
def product(num1, num2):
    return num1 * num2
print(product(5, 6))
print()

# 27. Day number to weekday
print("Question 27:")
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
day_num = int(input("6: "))
print(days[day_num - 1])
print()

# 28. Month number to month
print("Question 28:")
months = ["January", "February", "March", "April", "May", "June", 
          "July", "August", "September", "October", "November", "December"]
month_num = int(input("5: "))
print(months[month_num - 1])
print()

# 29. Five scores
print("Question 29:")
scores = []
for i in range(5):
    score = float(input(f"80 {i+1}: "))
    scores.append(score)
print("Scores:", scores)
print()

# 30. Student record
print("Question 30:")
name = input("daniel, david, emma, subomi: ")
age = int(input("16, 14, 19, 17: "))
score = float(input("50, 40, 100, 70: "))
student_record = {"Name": name, "Age": age, "Score": score}
print("\n--- Student Record ---")
for key, value in student_record.items():
    print(f"{key}: {value}")