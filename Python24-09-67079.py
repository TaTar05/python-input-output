# ===== Input =====
# รับรหัสสินค้าในรูปแบบ เช่น BCS-101
product_code = input("กรุณาใส่รหัสสินค้า (เช่น BCS-101): ")


# ===== Calculation =====
# ใช้ String Slicing ดึงเฉพาะตัวเลขหลังเครื่องหมาย '-'
# ตำแหน่งตัวเลขเริ่มตั้งแต่ index ที่ 4 เป็นต้นไป
number_part = product_code[4:]

# แปลงตัวเลขจาก String เป็น int
number = int(number_part)

# นำตัวเลขไปบวกเพิ่ม 1
new_number = number + 1


# ===== Output =====
# แสดงผลลัพธ์
print("ตัวเลขที่ดึงออกมา:", number)
print("ผลลัพธ์หลังบวกเพิ่ม 1:", new_number)
