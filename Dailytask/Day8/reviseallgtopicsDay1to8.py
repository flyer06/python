
# 1. Variables
name = "Prakash"
age = 21
print("Variables")
print(name, age)

# 2. Data Types
print("Data Types")
a = 10
b = 10.5
c = "Python"
d = True
print(type(a), type(b), type(c), type(d))

# 3. Input and Output
print("Input and Output")
name = input("Enter your name: ")
print("Welcome", name)

# 4. Type Casting
print("Type Casting")
a = "10"
b = int(a)
print(b + 5)

# 5. Arithmetic Operators
print("Arithmetic Operators")
a = 10
b = 5
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)

# 6. Comparison Operators
print("Comparison Operators")
print(a > b)
print(a < b)
print(a == b)
print(a != b)

# 7. Logical Operators
print("Logical Operators")
print(a > 5 and a < 20)
print(a > 15 or a < 20)
print(not(a > 5))

# 8. Assignment Operators
print("Assignment Operators")
x = 10
x += 5
print(x)
x -= 2
print(x)
x *= 2
print(x)

# 9. If Statement
print("If Statement")
age = 21
if age >= 18:
    print("Eligible")

# 10. If Else
print(" If Else")
num = 10
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 11. Ladder If Else
print("Ladder If Else")
mark = 85
if mark >= 90:
    print("Grade A")
elif mark >= 70:
    print("Grade B")
elif mark >= 50:
    print("Grade C")
else:
    print("Fail")

# 12. Nested If Else
print("Nested If Else")
age = 22
if age >= 18:
    if age >= 21:
        print("Eligible")
    else:
        print("Wait")
else:
    print("Not Eligible")

# 13. Match Case
print("Match Case")
day = 2
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid Day")

# 14. For Loop
print(" For Loop")
for i in range(1, 6):
    print(i, end=" ")

# 15. While Loop
print("While Loop")
i = 1
while i <= 5:
    print(i, end=" ")
    i += 1

# 16. Break and Continue
print(" Break")
for i in range(1, 6):
    if i == 4:
        break
    print(i, end=" ")

print("Continue")
for i in range(1, 6):
    if i == 3:
        continue
    print(i, end=" ")

# 17. Number Series
print("Number Series")
for i in range(2, 21, 2):
    print(i, end=" ")

# 18. String
print("String")
word = "Python"
print(word)
print(len(word))
print(word.upper())
print(word.lower())

# 19. String Slicing
print("String Slicing")
print(word[0:3])
print(word[2:5])
print(word[:4])
print(word[::-1])

# 20. List
print("List")
numbers = [10, 20, 30, 40]
print(numbers)
print(numbers[0])
numbers.append(50)
print(numbers)
numbers.remove(20)
print(numbers)

# 21. List Slicing
print(" List Slicing")
numbers = [10, 20, 30, 40, 50, 60]
print(numbers[0:3])
print(numbers[2:5])
print(numbers[:4])
print(numbers[::2])
print(numbers[::-1])

# 22. Tuple
print("Tuple")
numbers = (10, 20, 30, 40)
print(numbers)
print(numbers[0])
print(len(numbers))
print(numbers.count(20))
print(numbers.index(30))

# 23. Tuple Slicing
print(" Tuple Slicing")
numbers = (10, 20, 30, 40, 50, 60, 70, 80)
print(numbers[0:3])
print(numbers[2:5])
print(numbers[:4])
print(numbers[3:])
print(numbers[-3:])
print(numbers[::2])
print(numbers[::-1])

# Additional: Fibonacci Series
print("Fibonacci Series")
a = 0
b = 1
while a < 50:
    print(a, end=" ")
    a, b = b, a + b

print("\n\nProgram Completed")
