#define a function
def palin(x):
    a=0
    b=len(x)-1
    while(a<b):
        if x[b]!=x[a]:
            return False
        a=a+1
        b=b-1
    return True

x=(2,3,4,4,3,2)

if palin(x):
    print(x,"is a palindrome.")
else:
    print(x,"is not a palindrome.")