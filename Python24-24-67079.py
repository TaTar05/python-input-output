# ===== Input =====
# รับคะแนนการทำงานของพนักงาน (0–100)
score = int(input("กรุณาใส่คะแนนการทำงาน (0-100): "))


# ===== Calculation / Grading =====
# ตรวจสอบช่วงคะแนนเพื่อกำหนดเกรด
if 80 <= score <= 100:
    grade = "Grade A (Excellent)"
elif 70 <= score <= 79:
    grade = "Grade B (Good)"
elif 50 <= score <= 69:
    grade = "Grade C (Fair)"
else:
    grade = "Grade D (Need Improvement)"


# ===== Output =====
# แสดงผลเกรดของพนักงาน
print("คะแนนการทำงาน:", score)
print("ผลการประเมิน:", grade)
