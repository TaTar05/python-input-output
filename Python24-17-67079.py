# ===== กำหนดรายชื่อพนักงานเดิม =====
employees = ["Somchai", "Suda", "Anan"]


# ===== Input =====
# รับชื่อพนักงานใหม่จำนวน 3 คน
for i in range(1, 4):
    new_employee = input(f"กรุณาใส่ชื่อพนักงานใหม่คนที่ {i}: ")
    employees.append(new_employee)  # เพิ่มชื่อพนักงานใหม่ลงใน List


# ===== Output =====
# แสดงรายชื่อพนักงานทั้งหมด
print("รายชื่อพนักงานทั้งหมด:", employees)

# แสดงจำนวนพนักงานทั้งหมดโดยใช้ len()
print("จำนวนพนักงานทั้งหมด:", len(employees))
