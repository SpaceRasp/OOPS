#creating class
class Person:
    #constructor - helping in creating objects
    def __init__(self,name,age, house):# these are attributes
        self.name=name
        self.age=age
        self.house=house    


    #Methods - functions created inside the class
    #3 types of methods - getter,setter and custom methods

    #Getter method
    def get_name(self):
        return self.name
    
    #setter method
    def set_house(self, new_house):
        self.house = new_house

    #Custom methods
    def show_details(self):
        print(f"Name is {self.name}, age is {self.age}, and house is {self.house}")

#Object
#an instance of a class
person1 = Person("Avaneesh", 14, "Emerald")

print(person1.get_name())

print(person1.set_house("ABC"))

person1.show_details()

person2 = Person("Bob", 60, "Pearl")

print(person2.get_name())

print(person2.set_house("ABC"))

person2.show_details()

class Rectangle:
    def __init__(self, width, length):
        self.width = width
        self.length = length    

    def calculate_perimeter(self):
        return 2 * (self.width + self.length)
    
    def calculate_area(self):
        return self.width * self.length
    
    def show_details(self):
        print(f"Width: {self.width}, Length: {self.length}")
    

r1 = Rectangle(4,5)

print(r1.calculate_perimeter())

print(r1.calculate_area())

r1.show_details()

r2 = Rectangle(3,6)

print(r2.calculate_perimeter())

print(r2.calculate_area())

r2.show_details()

