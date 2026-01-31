# ===== Input =====
# รับยอดขายทั้งหมดจากผู้ใช้ และแปลงเป็นชนิดข้อมูล float
total_sales = float(input("กรุณาใส่ยอดขายทั้งหมด (บาท): "))


# ===== Calculation =====
# ตรวจสอบเงื่อนไขยอดขาย
if total_sales > 100000:
    commission_rate = 0.05   # ค่าคอมมิชชัน 5%
else:
    commission_rate = 0.02   # ค่าคอมมิชชัน 2%

# คำนวณค่าคอมมิชชัน
commission = total_sales * commission_rate


# ===== Output =====
# แสดงผลค่าคอมมิชชันที่ได้รับ
print("ยอดขายทั้งหมด:", total_sales)
print("อัตราค่าคอมมิชชัน:", commission_rate * 100, "%")
print("ค่าคอมมิชชันที่ได้รับ:", commission)
