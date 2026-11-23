#recursion
def cube(num):
    return num*num*num

def condition(num):
    if num%3==0:
        a=int(input("Enter a number: "))
        return cube(a)
    else:
        return False

print("The cube is",condition(9))