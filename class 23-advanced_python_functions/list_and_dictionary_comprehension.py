#list comprehension
num=[2,5,6,8,9,11]
even_num={x for x in num if x%2==0}
print("These are the even numbers from the num list",even_num)

#dictionary comprehension
dict1={str(x):x**2 for x in {1,2,3,4,5}}
print(dict1)