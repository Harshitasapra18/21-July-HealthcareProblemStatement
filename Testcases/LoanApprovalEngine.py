MonthlySalary = int(input("Enter Monthly Salary: "))
CreditScore = int(input("Enter Credit Score: "))
ExistingLoanAmount = int(input("Enter Existing Loan Amount: "))
EmploymentType = input("Enter Employment Type: ")

if MonthlySalary > 80000 and CreditScore > 750 and ExistingLoanAmount < 20000:
    print("Loan Approved Immediately")

elif MonthlySalary > 50000 and CreditScore > 650:
    print("Loan Approved with Caution")

elif CreditScore < 600:
    print("Loan Rejected")

else:
    print("Manual Review Required")