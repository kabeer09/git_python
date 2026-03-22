# class Car:
#     def __init__(self,brand,model):
#         self.__brand = brand
#         self.model = model
        
#     def full_name(self):
#         return f"{self.__brand},{self.model}"
    
# class ElectricCar(Car):
#     def __init__(self,brand,model,battery_size):
#         super().__init__(brand,model)
#         self.battery_size = battery_size
        
# my_car = Car("Toyata","Carolo")

# print(my_car.brand)
# print(my_car.model)
# print(my_car.full_name())

# my_tesla = ElectricCar("Tata","Ev Hybride","24 KwH")
# print(my_tesla.brand)
# print(my_tesla.model)
# print(my_tesla.battery_size)
# print(my_tesla.full_name())



# class Student:
#     def __init__(self, name,marks,status):
#         self.name = name
#         self.marks = marks
#         self.status = status
        
#     def student_info(self):
#         print(f"name: {self.name},marks: {self.marks}, status: {self.status}")
        
        
# s1 = Student("Kabeer",98,"Pass")
# print(s1.name)
# print(s1.marks)
# print(s1.status)
# s1.student_info()



# class Car:
#     def __init__(self,Brand,Series,Price=0):
#         self.Brand = Brand
#         self.Series = Series
#         self.Price = Price
        
#     def car_info(self):
#         print(f"Brand: {self.Brand}, Series: {self.Series}, price: {self.Price}")
        
# car1 = Car("BMW","BM04","1 CR")
# car2 = Car("Audi","Au01","75 Lakh")

# print(car1.Brand)
# print(car1.Series)
# print(car1.Price)
# car1.car_info()
# car2.car_info()
    
    
    
# class Bank:
    
#     def __init__(self,balance):
#         self.__balance = balance
        
        
#     def deposite(self,amount):
#         self.amount = amount
#         self.__balance += amount
        
#     def withdraw(self,amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("insuffient balance")
            
#     def account_status(self):
#         return self.__balance
    
# acc1 = Bank(1100)
# print(acc1.account_status())

# acc1.deposite(500)
# print(acc1.account_status())

# acc1.withdraw(1600)
# print(acc1.account_status())

# acc1.withdraw(2000)
# print(acc1.account_status())

# acc1.deposite(500)
# print(acc1.account_status())





# class Animals:
#     def sound(self):
#         print("Animals make sounds")

# class Cat(Animals):
#     def sound(self):
#         print("Cat meows")

# class Dog(Animals):
#     def sound(self):
#         print("Dog barks")

# c = Cat()
# d = Dog()

# c.sound()
# d.sound()






# class Grandfather:
#     def grandfather_skill(self):
#         print("Education")

# class Father(Grandfather):
#     def father_skill(self):
#         print("how drive a car")
#     def show(self):
#         Grandfather.grandfather_skill(self)
        
# class Mother:
#     def mother_skill(slef):
#         print("How To Cook A foods")
        
# class Child(Father,Mother):
#     def show(self):
#         Grandfather.grandfather_skill(self)
#         Father.father_skill(self)
#         Mother.mother_skill(self)
        
# # f = Father()
# # f.show()

# c = Child()
# c.show()





class Shape:
    def area(self):
        pass

class Square(Shape):
    def __init__(self,side):
        self.side = side
        
    def area(self):
        print(f"area of square: {self.side ** 2}")
         
    
class Rectangle(Shape):
    def __init__(self,l,b):
        self.l = l
        self.b = b
        
    def area(self):
         print(f"area of rectange: {self.l * self.b}")
        

shapes = [Square(2), Rectangle(4, 5)]

for shape in shapes:
     shape.area()

        









        
        
    
        
        
        
    