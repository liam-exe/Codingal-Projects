dict_a={'a':1,'b':5,'c':2,'d':5,'e':7,'f':12,'g':4,'h':5}
print("The original dictionary is",dict_a)

value=5
count=0

for key in dict_a:
    if dict_a[key]==value:
        count=count+1

print("The number of times",value,"appeared is",count)
