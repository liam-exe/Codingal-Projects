#creating a dictionary
my_dict={'name':'liam','age':11,'school':'GMSP','class':7}
print(my_dict)

#specific value fetching by giving the key
print(my_dict['school'])

#adding a new key and value to a dictionary
my_dict['grade']=5
my_dict['gender']='male'
print("Student details of Liam",my_dict)

#change the value of ann existing key in a dictionary
my_dict['class']=8
print("Student details of Liam",my_dict)

#deleting a specific piece of data
print(my_dict.pop('school'))
print("Student details of Liam",my_dict)

#deleting an item
print(my_dict.popitem())
print("Student details of Liam",my_dict)

#removing all items
my_dict.clear()
print(my_dict)

#delete the whole dictionary
del my_dict
