correct_pin="2015"
try:
    entered_pin=input("Enter your pin: ")
    if entered_pin!=correct_pin:
        raise ValueError("Incorrect pin!")

except ValueError:
    print("Wrong pin. Please try again.")

else:
    print("Access granted!")

finally:
    print("Session Ended. Have a nice day!")