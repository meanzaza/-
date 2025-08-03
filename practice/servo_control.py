from pyfirmata2 import Arduino, util
import time

# ───────────── 1) เชื่อมต่อบอร์ด ─────────────
board = Arduino('COM4')
print("เริ่มการทำงาน")
servo_pin = board.get_pin('d:8:s')
time.sleep(1)

# ───────────── 2) กำหนดมุมเริ่มต้น ─────────────
current_angle = 90
servo_pin.write(current_angle)
time.sleep(0.5)

# ───────────── 3) ฟังก์ชันขยับอย่างนุ่มนวล ─────────────
def move_servo(target_angle, step_delay=0.001):
    """ขยับเซอร์โวจาก current_angle ไปยัง target_angle อย่างนุ่มนวล"""
    global current_angle
    target_angle = max(0, min(180, target_angle))  # จำกัดมุมไม่ให้เกินขอบเขต

    step = 1 if target_angle > current_angle else -1

    for angle in range(current_angle, target_angle + step, step):
        servo_pin.write(angle)
        time.sleep(step_delay)

    current_angle = target_angle

def turn_left(step):
    move_servo(current_angle - step)

def turn_right(step):
    move_servo(current_angle + step)

def center_servo():
    move_servo(90)

# ───────────── 4) ทดสอบ ─────────────
try:
    print("📍 เริ่มควบคุมเซอร์โวมอเตอร์แบบ Smooth (Ctrl-C เพื่อหยุด)")

    while True:
        turn_left(60)
        time.sleep(2)
        turn_right(120)
        time.sleep(2)

except KeyboardInterrupt:
    print("\n⛔ หยุดการทำงานแล้ว")

finally:
    board.exit()
    print("🚪 ปิดการเชื่อมต่อบอร์ดเรียบร้อย")
