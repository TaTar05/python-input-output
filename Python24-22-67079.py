# ===== Input =====
# รับน้ำหนักสินค้าจากผู้ใช้ (หน่วยกิโลกรัม)
weight = float(input("กรุณาใส่น้ำหนักสินค้า (กก.): "))


# ===== Calculation =====
# ตรวจสอบน้ำหนักสินค้าเพื่อคำนวณค่าจัดส่ง
if weight <= 2:
    shipping_cost = 50  # ค่าส่งคงที่ 50 บาท
else:
    # น้ำหนักเกิน 2 กก. คิดเพิ่มกิโลกรัมละ 20 บาท
    extra_weight = weight - 2
    shipping_cost = 50 + (extra_weight * 20)


# ===== Output =====
# แสดงค่าจัดส่งสินค้า
print("น้ำหนักสินค้า:", weight, "กก.")
print("ค่าจัดส่งสินค้า:", shipping_cost, "บาท")
