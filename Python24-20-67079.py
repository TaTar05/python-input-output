# ===== กำหนด Username และ Password ที่ถูกต้อง =====
correct_username = "manager"
correct_password = "1234"


# ===== Input =====
# รับ Username จากผู้ใช้
username = input("กรุณาใส่ Username: ")

# รับ Password จากผู้ใช้
password = input("กรุณาใส่ Password: ")


# ===== Calculation / Check =====
# ตรวจสอบว่า Username และ Password ถูกต้องหรือไม่
if username == correct_username and password == correct_password:
    # กรณีข้อมูลถูกต้องทั้งคู่
    print("Welcome Manager")
else:
    # กรณีข้อมูลไม่ถูกต้อง
    print("Username หรือ Password ไม่ถูกต้อง")
