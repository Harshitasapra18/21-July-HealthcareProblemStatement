CPUUsage = float(input("Enter CPU Usage (%): "))
MemoryUsage = float(input("Enter Memory Usage (%): "))
DiskUsage = float(input("Enter Disk Usage (%): "))
NetworkLatency = float(input("Enter Network Latency (ms): "))

if CPUUsage > 90 and MemoryUsage > 85:
    print("Critical Alert")

elif DiskUsage > 95:
    print("Storage Critical")

elif NetworkLatency > 100:
    print("Network Issue")

elif CPUUsage > 70 or MemoryUsage > 70 or DiskUsage > 80:
    print("Warning")

else:
    print("Server is Healthy")