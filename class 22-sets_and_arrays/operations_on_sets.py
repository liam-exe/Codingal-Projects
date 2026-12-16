#creating a set with duplicate elements
a={1,2,3,4,5,4,3,2,1}
print("A set without duplicate elements: ",a)

#adding new elements to a set
a.add(7)
print("Set A after adding a new element: ",a)

#a set with different types of values
b={'liam',2,0,1,5,3.14,(4,3,2,1)}
print("A set with different values: ",b)

#delete elements from a set
print("Original: ",a)
a.pop()
print("After deleting an element: ",a)