try:
    num1=int(input("Enter the first number: "))
    num2=int(input("Enter the second number: "))
    div=num1/num2

except ZeroDivisionError:
    print("You cannot divide by zero!")

except SyntaxError:
    print("There is a syntax error!")

except:
    print("Wrong input!")

else:
    print(num1,"divided by",num2,"is",div)

finally:
    print("Have a nice day!")