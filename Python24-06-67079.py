# ===== Input =====
# รับรหัสไปรษณีย์เป็นตัวเลข (int)
postcode = int(input("กรุณาใส่รหัสไปรษณีย์: "))

# รับรหัสจังหวัดเป็นข้อความ (string)
province_code = input("กรุณาใส่รหัสจังหวัด: ")


# ===== Casting =====
# แปลงรหัสไปรษณีย์จากชนิด int เป็น string
postcode_str = str(postcode)


# ===== Output =====
# นำรหัสจังหวัด (string) มาต่อกับรหัสไปรษณีย์ (string)
full_address_code = province_code + " " + postcode_str

# แสดงผลที่อยู่ที่สมบูรณ์
print("รหัสที่อยู่ที่สมบูรณ์คือ:", full_address_code)
