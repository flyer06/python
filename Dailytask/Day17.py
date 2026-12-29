class Vehicle:
    def start(self):
        print("Vehicle is starting")


class Car(Vehicle):
    def start(self):
        print("Car is starting with a key")


class Bike(Vehicle):
    def start(self):
        print("Bike is starting with a button")


obj1 = Car()
obj2 = Bike()

obj1.start()
obj2.start()
