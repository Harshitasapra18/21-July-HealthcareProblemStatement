ApplicantName = input("Enter applicant name: ")
ApplicantAge = int(input("Enter age: "))
MonthlySalary = int(input("Enter monthly salary: "))
TotalWorkExperience = int(input("Enter work experience in years: "))
CreditScore = int(input("Enter credit score: "))
ExistingMonthlyEMI = int(input("Enter existing monthly EMI: "))

if ApplicantAge < 21 or ApplicantAge > 58:
    print(f"Applicant Name: {ApplicantName}")
    print("Loan Application Status: Rejected")
    print("Reason: Age must be between 21 and 58 years.")

elif TotalWorkExperience < 2:
    print(f"Applicant Name: {ApplicantName}")
    print("Loan Application Status: Rejected")
    print("Reason: Minimum work experience required is 2 years.")

elif CreditScore < 650:
    print(f"Applicant Name: {ApplicantName}")
    print("Loan Application Status: Rejected")
    print("Reason: Credit score is below 650.")

elif MonthlySalary < 25000:
    print(f"Applicant Name: {ApplicantName}")
    print("Loan Application Status: Rejected")
    print("Reason: Minimum monthly salary required is ₹25,000.")

elif ExistingMonthlyEMI > MonthlySalary * 0.40:
    print(f"Applicant Name: {ApplicantName}")
    print("Loan Application Status: Rejected")
    print("Reason: Existing EMI exceeds 40% of monthly salary.")

else:
    if MonthlySalary < 40000:
        MaximumLoanAmount = 200000

    elif MonthlySalary < 60000:
        MaximumLoanAmount = 500000

    elif MonthlySalary < 100000:
        MaximumLoanAmount = 1000000

    else:
        MaximumLoanAmount = 1500000

    print(f"Applicant Name: {ApplicantName}")
    print("Loan Application Status: Eligible")
    print(f"Maximum Loan Amount: {MaximumLoanAmount}")