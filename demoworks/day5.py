'''class phone:

    
   def getdetails(self):
         self.id = int(input("Enter The Id"))
         self.name = input("Enter Phone Name")
         self.price = int(input("Enter The Price"))

   def displaydetails(self):
        print(" Id ",self.id," Name ",self.name, " Price ",self.price)


phone_1=phone()
phone_2=phone()   



phone_1.getdetails()
phone_2.getdetails()


phone_1.displaydetails()
phone_2.displaydetails()'''



class student:

    
    def getdetails(self):
        self.rollno = int(input("Enter The Rollno"))
        self.name = input("Enter The Name")
        self.sub1 = int(input("Enter The Sub1 Mark"))
        self.sub2 = int(input("Enter The Sub2 Mark"))
        self.sub3 = int(input("Enter The Sub3 Mark"))
        self.sub4 = int(input("Enter The Sub4 Mark"))
        self.sub5 = int(input("Enter The Sub5 Mark"))

    def displaydetails(self):
        print("Rollno: ",self.rollno)
        print("Name: ",self.name)
        print("Average mark :",((self.sub1+ self.sub2+self.sub3+self.sub4+self.sub5)/5))



std1=student()
std1.getdetails()
std1.displaydetails()               
               
