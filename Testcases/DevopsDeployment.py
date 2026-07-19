TestCoverage = float(input("Enter Test Coverage Percentage: "))
SecurityScanStatus = input("Enter Security Scan Status (Pass/Fail): ")
CodeReviewStatus = input("Enter Code Review Status (Pass/Pending): ")
EnvironmentType = input("Enter Environment Type: ")

if SecurityScanStatus == "Fail":
    print("Deployment Rejected")

elif EnvironmentType == "Production" and TestCoverage >= 80 and SecurityScanStatus == "Pass" and CodeReviewStatus == "Pass":
    print("Production Deployment Approved")

elif EnvironmentType == "Staging" and SecurityScanStatus == "Pass":
    print("Staging Deployment Approved with Warning")

elif EnvironmentType == "Development" and CodeReviewStatus == "Pending":
    print("Conditional Approval")

else:
    print("Deployment Not Approved")