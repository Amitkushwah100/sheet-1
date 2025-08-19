#    9. WAP to check whether a year is a leap year or not.


year = int(input("enter a year : "))
if((year%400==0)or(year%4==0 and year%100 !=0)):
    print("this is a leap year")
else:
    print("this is not leap year ")    