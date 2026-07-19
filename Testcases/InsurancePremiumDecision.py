CustomerAge = int(input("Enter Customer Age: "))
SmokingHabit = input("Enter Smoking Habit (Yes/No): ")
BMI = float(input("Enter BMI: "))
PreExistingDisease = input("Enter Pre-existing Disease Status (Severe/No): ")

if PreExistingDisease == "Severe" and CustomerAge > 60:
    print("Insurance Rejected")

elif SmokingHabit == "Yes" and CustomerAge > 50:
    print("High Premium")

elif BMI > 25:
    print("Medium Premium")

elif CustomerAge < 40 and PreExistingDisease == "No" and SmokingHabit == "No":
    print("Low Premium")

else:
    print("Standard Premium")