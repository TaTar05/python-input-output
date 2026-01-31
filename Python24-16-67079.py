# ===== กำหนดข้อมูลสินค้าในคลัง =====
# Dictionary เก็บชื่อสินค้า (key) และราคา (value)
products = {
    "Apple": 50,
    "Banana": 20,
    "Orange": 30,
    "Mango": 45
}


# ===== Input =====
# รับชื่อสินค้าที่ต้องการค้นหาราคา
product_name = input("กรุณาใส่ชื่อสินค้าที่ต้องการดูราคา: ")


# ===== Calculation / Lookup =====
# ตรวจสอบว่าสินค้ามีอยู่ในคลังหรือไม่
if product_name in products:
    price = products[product_name]  # ดึงราคาสินค้า
    print(f"ราคาของ {product_name} คือ {price} บาท")
else:
    # กรณีไม่พบสินค้าในคลัง
    print("ไม่พบสินค้านี้ในคลัง")
