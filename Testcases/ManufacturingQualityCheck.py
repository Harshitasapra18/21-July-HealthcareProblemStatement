DefectCount = int(input("Enter Defect Count: "))
MachineTemperature = float(input("Enter Machine Temperature: "))
ProductionSpeed = float(input("Enter Production Speed: "))
OperatorExperience = int(input("Enter Operator Experience (in years): "))
DefectRising = input("Are Defects Rising? (Yes/No): ")

if DefectCount > 10:
    print("Batch Rejected")

elif MachineTemperature > 90 and ProductionSpeed > 100:
    print("Risk")

elif OperatorExperience < 2 and DefectRising == "Yes":
    print("Warning")

else:
    print("Batch Accepted")