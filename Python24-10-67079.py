# ===== Input =====
# รับชื่อบริษัทจากผู้ใช้ (ชนิดข้อมูล String)
company_name = input("กรุณาใส่ชื่อบริษัท: ")


# ===== Calculation =====
# แปลงชื่อบริษัททั้งหมดเป็นตัวพิมพ์เล็ก
company_name_lower = company_name.lower()

# นับจำนวนตัวอักษร 'a' ในชื่อบริษัท
count_a = company_name_lower.count('a')


# ===== Output =====
# แสดงผลจำนวนตัวอักษร 'a'
print("จำนวนตัวอักษร 'a' ในชื่อบริษัทคือ:", count_a)
