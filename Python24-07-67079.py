# ===== Input =====
# รับชื่อจริงจากผู้ใช้ (ชนิดข้อมูล String)
first_name = input("กรุณาใส่ชื่อจริง: ")

# รับนามสกุลจากผู้ใช้ (ชนิดข้อมูล String)
last_name = input("กรุณาใส่นามสกุล: ")


# ===== Calculation =====
# ดึง 3 ตัวแรกของชื่อจริง
first_part = first_name[:3]

# ดึง 3 ตัวแรกของนามสกุล
last_part = last_name[:3]

# นำชื่อและนามสกุลมาต่อกัน และแปลงเป็นตัวพิมพ์เล็กทั้งหมด
username = (first_part + last_part).lower()


# ===== Output =====
# แสดง Username ที่สร้างได้
print("Username ของคุณคือ:", username)
