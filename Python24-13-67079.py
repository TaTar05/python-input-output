# ===== สร้าง List ว่างสำหรับเก็บยอดขาย =====
sales = []

# ===== Input =====
# รับยอดขายจากผู้ใช้จำนวน 5 วัน
for day in range(1, 6):
    amount = float(input(f"กรุณาใส่ยอดขายวันที่ {day}: "))
    sales.append(amount)  # เพิ่มยอดขายแต่ละวันลงใน List

# ===== Calculation =====
# คำนวณผลรวมยอดขายทั้งหมด
total_sales = sum(sales)

# หายอดขายที่มากที่สุด
max_sales = max(sales)

# ===== Output =====
# แสดงข้อมูลยอดขายทั้งหมด
print("ยอดขายทั้ง 5 วัน คือ:", sales)

# แสดงผลรวมยอดขาย
print("ผลรวมยอดขายทั้งหมด:", total_sales)

# แสดงยอดขายสูงสุด
print("ยอดขายสูงสุด:", max_sales)
