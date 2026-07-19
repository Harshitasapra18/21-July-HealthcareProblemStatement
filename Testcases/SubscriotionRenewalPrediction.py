MonthlyUsage = float(input("Enter Monthly Usage: "))
MissedPayments = int(input("Enter Number of Missed Payments: "))
SupportTickets = int(input("Enter Support Tickets Count: "))
SatisfactionScore = float(input("Enter Satisfaction Score (out of 10): "))

if MonthlyUsage > 100 and SatisfactionScore >= 8:
    print("Likely to Renew")

elif MonthlyUsage < 30 and SupportTickets > 5:
    print("High Churn Risk")

elif MissedPayments > 2:
    print("Payment Risk")

else:
    print("Moderate Renewal Probability")