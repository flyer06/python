#Public Variable


class student:


    def initialize(self):

        self.a=100


s1=student()
s1.initialize()


print(s1.a)



#Private variable



class student:

    def initialize(self):
        self.__a = 100



    def show(self):
        print(self.__a)


s1=student()

s1.initialize()

s1.show()

#Name Mangling


class student:
    def initialize(self):
        self.__a = 100


s1=student()
s1.initialize()

print(s1._student__a)












