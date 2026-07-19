PatientAge = int(input("Enter Patient Age: "))
OxygenLevel = float(input("Enter Oxygen Level (%): "))
HeartRate = int(input("Enter Heart Rate: "))
SymptomSeverity = input("Enter Symptom Severity (Mild/Moderate/Severe): ")

if OxygenLevel < 90:
    print("Emergency")

elif PatientAge >= 60 and SymptomSeverity == "Severe":
    print("High Priority")

elif SymptomSeverity == "Mild":
    print("General Queue")

else:
    print("Medium Priority")