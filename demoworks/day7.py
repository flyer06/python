'''class developer1:
    def pk(self):
        print("its is pk")
    def vk(self):
        print("its is vk")
class developer2(developer1):
    pass

obj2=developer2()


obj2.pk()
obj2.vk()




class developer1:
    def pk(self):
        print("its is pk")# virtual function
    def vk(self):
        print("its is vk")


class developer2(developer1):
    def pk(self):# function overriding : redefinition
        print("its is new pk")




obj2=developer2()


obj2.pk()
obj2.vk()  '''      



from abc import ABC,abstractmethod


class XBank(ABC):
    
    
    def deposit(self):
        pass
    
     
    def withdraw(self):
        pass


class hdfc(XBank):
    def deposit(self):
        print("min 100000")

    def withdraw(self):
        print("min 10000")
    


class ccc(XBank):
    def deposit(self):
        print("min 10000")

    def withdraw(self):
        print("min 1000")


h1=hdfc()
c1=ccc()





h1.deposit()
c1.deposit()


h1.withdraw()
c1.withdraw()



    
