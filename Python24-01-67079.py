# ===== Input =====
# รับราคาทุนจากผู้ใช้ และแปลงเป็นชนิดข้อมูล float
cost_price = float(input("กรุณาใส่ราคาทุนสินค้า: "))

# รับราคาขายจากผู้ใช้ และแปลงเป็นชนิดข้อมูล float
sell_price = float(input("กรุณาใส่ราคาขายสินค้า: "))


# ===== Calculation =====
# คำนวณกำไรสุทธิ = ราคาขาย - ราคาทุน
profit = sell_price - cost_price


# ===== Output =====
# แสดงกำไรสุทธิ
print("กำไรสุทธิที่ได้คือ:", profit)

# ตรวจสอบว่ากำไรเป็นชนิดข้อมูล float หรือไม่
print("กำไรเป็นชนิดข้อมูล float หรือไม่:", isinstance(profit, float))
