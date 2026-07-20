TransactionAmount = float(input("Enter Transaction Amount: "))
LocationMismatch = input("Location Mismatch (Yes/No): ")
UnusualLoginTime = input("Unusual Login Time (Yes/No): ")
AccountAge = int(input("Enter Account Age (in months): "))
RepeatedUnusualActivity = input("Repeated Unusual Activity (Yes/No): ")

if TransactionAmount > 100000 and LocationMismatch == "Yes":
    print("Fraud Alert")

elif AccountAge < 6 and UnusualLoginTime == "Yes":
    print("Risk Alert")

elif TransactionAmount >= 50000 and RepeatedUnusualActivity == "Yes":
    print("Transaction Under Review")

else:
    print("Transaction Approved")
