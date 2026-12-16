#no parameter,no return
'''def addition ():
    a=100
    b=200
    c=a+b
    print("result is ",c)
addition()


#with parameter,no return
def addition (a,b):
    c=a+b
    print("result is",c)
addition(1000,500)


#with parameter,with return 
def addition (a,b):
    c=a+b
    return c
a=1000
b=2000
result=addition(a,b)
print (result)


#no parameter,with return

def addition():
    a=1000
    b=25
    return a+b
result = addition()
print (result)'''

#no parameter,no return

def leapyear():
    year =int(input("enter the year"))
    r= year%4
    if r==0:
        print("it is a leap year")
    else:
        print("it is not a leap year")
leapyear()



#with parameter,no return

def leapyear( year ):

    r = year % 4

    if r==0:
        print(" leap year")
    else:
        print(" not a leap year " )

year = int( input("enter a year" ) )
leapyear(year)

#with parameter, with return type


def leapyear( year ):   
        r = year % 4
        if r==0:
            return "leap year"
        else:
            return "not a leap year"
    
year = int( input("enter a year") )
result =  leapyear( year )
print( result )

#no parameter, with return type

def leapyear(  ):
    year = int( input("enter a year") )
    r = year % 4
    if r==0:
        return "leap year"
    else:
        return "not a leap year"
result =  leapyear(  )
print( result )









