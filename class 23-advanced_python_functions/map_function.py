#add 2 lists using map and lambda
list1=[1,3,5,7]
list2=[2,4,6,8]
result=map(lambda a,b:a+b,list1,list2)
print("The addition of two lists elements",list(result))

#find the square of each element in a list using only map
num=[3,5,8,6,2]
def square(a):
    return a*a

result=list(map(square,num))
print("The square of the elements in num list is",result)