EntranceExamScore = float(input("Enter Entrance Exam Score: "))
Percentage12th = float(input("Enter 12th Percentage: "))
Category = input("Enter Category: ")
ExtracurricularScore = float(input("Enter Extracurricular Score: "))

if EntranceExamScore >= 90 and Percentage12th >= 85:
    print("Direct Admission")

elif Category == "Reserved" and EntranceExamScore >= 70 and Percentage12th >= 60:
    print("Direct Admission with Relaxation")

elif EntranceExamScore >= 60 and ExtracurricularScore >= 80:
    print("Waitlist")

elif EntranceExamScore < 50:
    print("Rejected")

else:
    print("Under Review")