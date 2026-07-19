IssueSeverity = input("Enter Issue Severity (Critical/Medium/Low): ")
Department = input("Enter Department: ")
BusinessImpact = input("Enter Business Impact (High/Medium/Low): ")
VIPUserStatus = input("Is User VIP? (Yes/No): ")

if IssueSeverity == "Critical" and VIPUserStatus == "Yes":
    print("Priority: P1")

elif IssueSeverity == "Critical" and BusinessImpact == "High":
    print("Priority: P1")

elif IssueSeverity == "Medium":
    print("Priority: P3")

elif IssueSeverity == "Low":
    print("Priority: P4")

else:
    print("Priority: P2")