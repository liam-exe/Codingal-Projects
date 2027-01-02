#creating a class
class vehicle:
    def __init__(self,name,maxspeed,colour):
        self.name=name
        self.maxspeed=maxspeed
        self.colour=colour

#creating an object
obj1=vehicle('BMW',225,'white')
print("The name of the car is",obj1.name)
print("The top speed is",obj1.maxspeed,"km/h")
print("The colour of the car is",obj1.colour)