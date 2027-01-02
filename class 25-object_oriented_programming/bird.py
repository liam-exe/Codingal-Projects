#creating a class
class bird:
    def __init__(self,name,colour):
        self.name=name
        self.colour=colour

#creating objects
parrot=bird('parrot','green')
pigeon=bird('pigeon','grey')

print(f"{parrot.name} is {parrot.colour} in colour.")
print(f"{pigeon.name} is {pigeon.colour} in colour.")
