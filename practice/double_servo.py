from pyfirmata2 import Arduino
import time

# ─────────────────── 1) เชื่อมต่อบอร์ด ───────────────────
board = Arduino('COM4')
print("เริ่มการทำงาน (Starting execution)")

# ─────────────────── 2) ตั้งขาเป็นโหมด Servo ─────────────
servo_pin_right = board.get_pin('d:6:s')
servo_pin_left = board.get_pin('d:5:s')

print("📍 ควบคุมเซอร์โวมอเตอร์ (ลื่นขึ้น) ที่ D8 และ D11 (กด Ctrl-C เพื่อหยุด)")

# ─────────────────── 3) ค่าที่ใช้ปรับความลื่น ─────────────
angle_step = 1         # เดินทีละ 5 องศา
delay_per_step = 0.03  # หน่วงเล็กน้อยแต่บ่อย (smooth)

try:
    while True:
        # ── PHASE 1: เปิด ──
        for angle_ref in range(0, 181, angle_step):
            angle_right = 180 - angle_ref
            angle_left = angle_ref

            servo_pin_right.write(angle_right)
            servo_pin_left.write(angle_left)

            print(f"➡ R: {angle_right}° | L: {angle_left}°")
            time.sleep(delay_per_step)

        time.sleep(3)

        # ── PHASE 2: ปิด ──
        for angle_ref in range(180, -1, -angle_step):
            angle_right = 180 - angle_ref
            angle_left = angle_ref

            servo_pin_right.write(angle_right)
            servo_pin_left.write(angle_left)

            print(f"⬅ R: {angle_right}° | L: {angle_left}°")
            time.sleep(delay_per_step)

        time.sleep(3)

except KeyboardInterrupt:
    print("\n🛑 หยุดการทำงานโดยผู้ใช้")
except Exception as e:
    print(f"❗ เกิดข้อผิดพลาด: {e}")
finally:
    board.exit()




