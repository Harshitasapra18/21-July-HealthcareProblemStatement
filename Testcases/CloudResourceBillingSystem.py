ComputeHours = int(input("Enter Compute Hours: "))
StorageUsed = int(input("Enter Storage Used: "))
SupportPlanType = input("Enter Support Plan Type: ")

if SupportPlanType == "Basic":
    print("Basic Plan")
    print("Fixed Support Fee")

elif SupportPlanType == "Premium":
    print("Premium Plan")
    print("Higher Support Fee")
    print("Discounted Compute Charges")

elif SupportPlanType == "Enterprise":
    print("Enterprise Plan")
    print("Custom Rate")
    print("Storage Discount")

else:
    print("Invalid Support Plan Type")