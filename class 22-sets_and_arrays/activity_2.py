#intersection & (finding the common element)
a={'blue','green','yellow'}
print("Set A: ",a)
b={'blue','orange','purple'}
print("Set B: ",b)
c={'blue','pink','red'}
print("Set C: ",c)

set_intsec=a.intersection(b,c)
print("Set after intersection",set_intsec)

#union (adding)
uni=a.union(b,c)
print("Two sets after union",uni)

#difference 
print("Difference between two sets",b.difference(a))
