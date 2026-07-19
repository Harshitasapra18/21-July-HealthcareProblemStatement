TotalPowerConsumption = float(input("Enter Total Power Consumption: "))
CoolingEfficiency = input("Enter Cooling Efficiency (Good/Poor): ")
RackLoadPercentage = float(input("Enter Rack Load Percentage: "))

if TotalPowerConsumption > 1000 and CoolingEfficiency == "Poor":
    print("Critical")

elif RackLoadPercentage > 85:
    print("Warning")

elif CoolingEfficiency == "Good" and 40 <= RackLoadPercentage <= 70:
    print("Normal")

else:
    print("Moderate Risk")