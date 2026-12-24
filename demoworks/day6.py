'''class myclass:
    def __init__(self):
        self.a=100
        self.b=2000

    def addition(self):
        self.c=self.a+self.b
        print("answer",self.c)


clss=myclass()
clss.addition()'''


'''class myclass:
    def __init__(self):
        print("called")
        self.a=100
        self.b=2000
        
    def addition(self):
        self.c=self.a+self.b
        print("answer",self.c)

    def sub(self):
        self.c=self.a-self.b
        print("answer",self.c)
m1=myclass()
m1.addition()
m1.sub()'''


class myclass_1:
    def initialize(self):
        self.a=1000
        self.b=10000

    def addition(self):
        
         self.c=self.a+self.b
         print("answer",self.c)

class myclass_2(myclass_1):

    
    def sub(self):
        
        self.c=self.b-self.a
        print("answer",self.c)


class myclass_3(myclass_2):

    def mul(self):

        self.c=self.a*self.b
        print("answer",self.c)

        
class myclass_4:
    def initialize_2(self):
        self.c= 100
        self.d= 200



class myclass_5(myclass_1,myclass_4):
    def div (self):
        self.t=self.a/self.c
        self.h=self.b/self.d
        print("ans",self.t,self.h)
    







m3=myclass_5()

m3.initialize()
m3.initialize_2()
m3.div()        
