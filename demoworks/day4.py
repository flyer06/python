
'''elements=[11,12, 13,14,15]
result=[ elmnt*10  for elmnt in elements] #
print( result )
    
elements=[11,12, 13,14,15]
result=[ elmnt  for elmnt in elements if elmnt%2 == 1] 
print( result )

elements=[11,12, 13,14,15]
result={ elmnt:elmnt**2  for elmnt in elements } 
print( result )


elements=[11,12, 13,14,15]
result= tuple( ( elmnt*10 for elmnt in elements ) )
print( result )


def calculatesalary(empid):
    return empid * 100


elements=[ 11,12,13,14,15 ]

result = list( map( calculatesalary, elements  ) )

print( result )


def calculatesalary(elmnt):
    if elmnt % 2 == 1:
        return True
    else:
        return False


elements=[ 11,12,13,14,15 ]

result = list( filter( calculatesalary, elements  ) )

print( result )'''



iterator

----------------------------------

elements=[ [10,20,30], [40,50,60], [70,80,90] ]

result = iter( elements )


print( next(result) )

print(" other codings...")


print( next(result) )

print( " other codings.... ")

print( next(result) )

print(" other codings..." )

generator
-----------------

def process( elements ):

    for elmnt in elements:
        yield elmnt * 100




elements=[10,20,30,40,50]


result=process(elements)

print( next(result) )

print(' other codings....')


print( next(result) )

print(' other codings....')


print( next(result) )

print(' other codings....')


print( next(result) )

print(' other codings....')


print( next(result) )

print(' other codings....')


print( next(result) )

print(' other codings....')


print(" thank u " )

--------------------------------


def process( elements ):
    for elmnt in elements:
        if len(elmnt) > 3:
            yield elmnt
        
        



elements=[ [10,20,30, 33, 37], [40,50], [70,80,90, 92] ]

result = process(elements)


print( next(result) )

print(" other codings...")


print( next(result) )

print( " other codings.... ")
