#import
import math

#create dictionary and empty list
grades={"John":80,"Liam":90,"Jack":75,"Mary":95,"Tom":55}
scores=[]

#calculate average of all scores
for i in grades:
    scores.append(grades[i])

for x in scores:
    total=sum(scores)

avg=total/len(scores)
print(f"The average of all the scores is {avg}")

#take input
a=input("Whose result do you want to find?  ")

if a=="John":
    print("John's result is",grades.get("John"))
elif a=="Liam":
    print("Liam's result is",grades.get("Liam"))
elif a=="Jack":
    print("Jack's result is",grades.get("Jack"))
elif a=="Mary":
    print("Mary's result is",grades.get("Mary"))
elif a=="Tom":
    print("Tom's result is",grades.get("Tom"))
else:
    print("The name you entered is not found. Please try another name!")

