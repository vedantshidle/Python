a=int(input("Enter your first subject Marks:"))
b=int(input("Enter your second subject Marks:"))
c=int(input("Enter your Third subject Marks:"))
d=int(input("Enter your fourth subject Marks:"))
e=int(input("Enter your fifth subject Marks:"))
total=a+b+c+d+e
per=(total/500)*100
if(per>90):
      print("A+ grades",per)
elif(per>75):
    printf("b Grades",per)
elif(per>45):
    print("c Grades",per)
else:
    print("Fail",per)
