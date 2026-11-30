name=input("Enter your name: ")
for i in name:
    if i=="a":
        print("A is found in",name)
        break
    else:
        print("A is not found in",name)