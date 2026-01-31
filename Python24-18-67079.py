# ===== Input =====
# รับชื่อนักศึกษา
student_name = input("กรุณาใส่ชื่อนักศึกษา: ")

# รับคะแนนสอบ 3 วิชา และแปลงเป็นชนิดข้อมูล int
score1 = int(input("กรุณาใส่คะแนนวิชาที่ 1: "))
score2 = int(input("กรุณาใส่คะแนนวิชาที่ 2: "))
score3 = int(input("กรุณาใส่คะแนนวิชาที่ 3: "))


# ===== Calculation =====
# สร้าง Dictionary เก็บคะแนนสอบของนักศึกษา
scores = {
    "วิชาที่ 1": score1,
    "วิชาที่ 2": score2,
    "วิชาที่ 3": score3
}

# คำนวณคะแนนรวมของนักศึกษา
total_score = sum(scores.values())


# ===== Output =====
# แสดงชื่อและคะแนนแต่ละวิชา
print("ชื่อนักศึกษา:", student_name)
print("คะแนนสอบแต่ละวิชา:", scores)

# แสดงคะแนนรวม
print("คะแนนรวมทั้งหมด:", total_score)
