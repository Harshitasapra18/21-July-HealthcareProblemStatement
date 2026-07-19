CartValue = float(input("Enter Cart Value: "))
CustomerType = input("Enter Customer Type: ")
CouponCode = input("Enter Coupon Code: ")
MembershipStatus = input("Enter Membership Status (Premium/Regular): ")

Discount = 0
ShippingCharge = 100

if CartValue > 5000:
    Discount = CartValue * 0.20

elif CartValue > 2000:
    Discount = CartValue * 0.10

if CouponCode == "SAVE10":
    Discount = Discount + (CartValue * 0.10)

if MembershipStatus == "Premium":
    ShippingCharge = 0

FinalPayableAmount = CartValue - Discount + ShippingCharge

print("Final Payable Amount:", FinalPayableAmount)