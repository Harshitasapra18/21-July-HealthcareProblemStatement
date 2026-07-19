EmployeeRating=int(input("Enter the Employee Rating: "))
YearsOfExperience=int(input("Enter the Years of Experience: "))
ProjectDeliveryStatus=input("Enter the Project Delivery Status (On Time/Delayed): ")
if EmployeeRating ==5 and YearsOfExperience>10 and ProjectDeliveryStatus=="On Time":
    print(" 30% of bonus")
elif EmployeeRating==4 and YearsOfExperience>7:
    print(" 20% of bonus")
elif EmployeeRating==3 and ProjectDeliveryStatus=="Delayed":
    print("5% of bonus")
else:
    print("No bonus")