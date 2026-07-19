AnnualIncome = int(input("Enter Annual Income: "))
Age = int(input("Enter Age: "))
InvestmentAmount = int(input("Enter Investment Amount: "))

# Calculate taxable income after investment deduction
TaxableIncome = AnnualIncome - InvestmentAmount

# Senior citizen exemption
if Age >= 60:
    TaxableIncome = TaxableIncome - 50000

# Make sure taxable income does not become negative
if TaxableIncome < 0:
    TaxableIncome = 0

# Calculate tax
if TaxableIncome < 500000:
    Tax = 0

elif TaxableIncome <= 1000000:
    Tax = TaxableIncome * 0.10

elif TaxableIncome <= 2000000:
    Tax = TaxableIncome * 0.20

else:
    Tax = TaxableIncome * 0.30

print("Taxable Income:", TaxableIncome)
print("Tax Amount:", Tax)