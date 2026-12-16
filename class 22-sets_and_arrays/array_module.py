#importing array module
import array as a

#making an array
arr=a.array('i',[7,2,7,4,5,6,7,8,7,1])
print(arr)

#frequency of an element
print("Number of times 7 appeared is",arr.count(7))

#reversing an array
print("Array before reverse: ",arr)
arr.reverse()
print("Array after reverse: ",arr)



