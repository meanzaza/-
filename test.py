from pyfirmata2 import Arduino
import time
import keyboard  # pip install keyboard

# ─────────────────── 1) เชื่อมต่อบอร์ด ───────────────────
board = Arduino('COM4')  # Change port if needed
print("🔌 Connected to Arduino")

# ─────────────────── 2) ตั้งขาเป็นโหมด Servo ─────────────
servo_pin_right = board.get_pin('d:6:s')
servo_pin_left = board.get_pin('d:5:s')
servo_pin_base = board.get_pin('d:9:s')  # center/base servo
servo_pin_grip = board.get_pin('d:2:s')

# ─────────────────── 3) ค่าเริ่มต้น ─────────────────────
delay_per_step = 0.01
angle_step = 1
angle_left = 90
angle_right = 90
angle_base = 90

print("🎮 Controls: W = up, S = down, A = left, D = right, Q = quit")

def move_servos(direction):
    global angle_left, angle_right

    if direction == "down":
        angle_left -= angle_step
        angle_right += angle_step
    elif direction == "up":
        angle_left += angle_step
        angle_right -= angle_step

    # Clamp to 0–180
    angle_left = max(0, min(180, angle_left))
    angle_right = max(0, min(180, angle_right))

    servo_pin_left.write(angle_left)
    servo_pin_right.write(angle_right)
    print(f"{'⬆' if direction == 'up' else '⬇'} R: {angle_right}° | L: {angle_left}°")
    time.sleep(delay_per_step)

def control_base_servo(direction):
    global angle_base

    if direction=='right':
        angle_base = max(0, angle_base - 1)  # Move left
        servo_pin_base.write(angle_base)
        print(f"⬅ Left: {angle_base}°")
        time.sleep(0.01)

    elif direction=='left':
        angle_base = min(180, angle_base + 1)  # Move right
        servo_pin_base.write(angle_base)
        print(f"➡ Right: {angle_base}°")
        time.sleep(0.01)

try:
    while True:
        if keyboard.is_pressed('w'):
            move_servos("up")
            time.sleep(0.02)  # Small delay for smooth movement

        if keyboard.is_pressed('s'):
            move_servos("down")
            time.sleep(0.02)

        if keyboard.is_pressed('a'):
            control_base_servo("left")

        if keyboard.is_pressed('d'):
            control_base_servo("right")

except KeyboardInterrupt:
    print("\n⛔ Interrupted by user")

finally:
    board.exit()
    print("🚪 Board disconnected.")
