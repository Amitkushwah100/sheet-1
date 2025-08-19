#   10. WAP to accept a number from 1 to 7 and display the name of the day, like 1 for Sunday, 2 for Monday, etc.

num = int(input("enter a number (1 to 7) : "))

if(num == 1):
    print("monday")

elif(num == 2):
    print("tuesday")    
elif(num == 3):
    print("wednesday")    
elif(num == 4):
    print("thrusday")    
elif(num == 5):
    print("friday")   
elif(num == 6):
    print("saturday")    
elif(num == 7):
    print("sunday")   
else:
    print("invalid")          