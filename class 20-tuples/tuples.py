#creating a tuple
tuple=(2,0,1,5)
print(tuple)

#tuple with different types of data
diff_data_types=(10,'liam',True,2.34)
print(diff_data_types)

#slicing
tuple_a=(10,20,30,50,80,30,75,30)
_slice=tuple_a[0:5]
print(_slice)

#number of count(repeated elements)
print(tuple_a.count(30))

#adding two tuples
addtuple=tuple + tuple_a
print(addtuple)