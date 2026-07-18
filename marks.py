# Marks of 5 student and find their count, sum and average
OS=int(input("Marks of OS is : "))
DBMS=int(input("Marks of DBMS is : "))
CN=int(input("Marks of CN is: "))
Maths=int(input("Marks of Maths is : "))
FLAT=int(input("Marks of FLAT is : "))
sum1=OS+DBMS+CN+Maths+FLAT
print(f"Sum is : {sum1}")
avg=sum1/3
print(f"Average is : {avg}")
length=len([OS,DBMS,CN,Maths,FLAT])
print(f"Length is : {length}")