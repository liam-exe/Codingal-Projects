#creating a class
class student:
    def __init__(self,name,age,grade):
        self.name=name
        self.age=age
        self.grade=grade

#creating an object
obj1=student('liam',11,5)

print(obj1.name)
print(obj1.age)
print(obj1.grade)