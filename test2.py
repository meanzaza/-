from pyfirmata2 import Arduino
import time
import keyboard  # pip install keyboard

# ─────────────────── 1) เชื่อมต่อบอร์ด ───────────────────
board = Arduino('COM4')  # Change port if needed
print("🔌 Connected to Arduino")

# ─────────────────── 2) ตั้งขาเป็นโหมด Servo ─────────────
servo_pin_right = board.get_pin('d:7:s')
servo_pin_left = board.get_pin('d:11:s')
servo_pin_base = board.get_pin('d:3:s')  # center/base servo
servo_pin_grip = board.get_pin('d:8:s')

# ─────────────────── 3) ค่าเริ่มต้น ─────────────────────
delay_per_step = 0.01
angle_step = 1
angle_left = 90
angle_right = 90
angle_base = 0
angle_grip = 0

servo_pin_right.write(90)

def control_grip_servo(direction):
    global angle_grip

    if direction=='right':
        angle_grip = max(0, angle_grip - 1)  # Move left
        servo_pin_grip.write(angle_grip)
        print(f"⬅ Left: {angle_grip}°")
        time.sleep(0.01)

    elif direction=='left':
        angle_grip = min(180, angle_grip + 1)  # Move right
        servo_pin_grip.write(angle_grip)
        print(f"➡ Right: {angle_grip}°")
        time.sleep(0.01)


try:
    while True:
        print(".")

        

except KeyboardInterrupt:
    print("\n⛔ Interrupted by user")

finally:
    board.exit()
    print("🚪 Board disconnected.")
