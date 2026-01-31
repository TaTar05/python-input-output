# ===== Input =====
# รับราคาสินค้าจากผู้ใช้ และแปลงเป็นชนิดข้อมูล float
price = float(input("กรุณาใส่ราคาสินค้า: "))


# ===== Calculation / Classification =====
# ตรวจสอบช่วงราคาสินค้า
if price < 500:
    category = "Economy"
elif 500 <= price <= 1500:
    category = "Standard"
else:
    category = "Premium"


# ===== Output =====
# แสดงประเภทของสินค้า
print("ราคาสินค้า:", price)
print("ประเภทสินค้า:", category)
