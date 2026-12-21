#Without Parameters and Without Return
def oddeven():
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

oddeven()


#With Parameters and Without Return


def oddeven(num):
    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

oddeven(10)


#Without Parameters and With Return


def oddeven():
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"

result = oddeven()
print(result)


#With Parameters and With Return

def oddeven(num):
    if num % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"

result = oddeven(15)
print(result)
