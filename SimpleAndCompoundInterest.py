p=float(input("Principal is :"))
r=float(input("Rate is : "))
t=float(input("Time is : "))
SI=(p*r*t)/100
print(f"Simple Interest is : {SI}")
CI=p*((1+ r/100)**t)-p
print(f"Compound interest is : {CI}")
