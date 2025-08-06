import time
import keyboard
from pyfirmata2 import Arduino

# Setup
board = Arduino(Arduino.AUTODETECT)
servo_pin1 = board.get_pin("d:6:s")  # Replace 9 with your servo pin
servo_pin2 = board.get_pin("d:3:s") 

angle1 = 90  # Start at mid-position
angle2 = 90
angle_step = 1
delay_per_step = 0.02

servo_pin1.write(90)
#servo_pin2.write(90)

def move_servo1(direction):
    global angle1
    if direction == "up":
        angle1 = min(180, angle1 + angle_step)
    elif direction == "down":
        angle1 = max(0, angle1 - angle_step)
    servo_pin1.write(angle1)
    print(f"Servo angle: {angle1}°")

def move_servo2(direction):
    global angle2
    if direction == "up":
        angle2 = min(180, angle2 + angle_step)
    elif direction == "down":
        angle2 = max(0, angle2 - angle_step)
    servo_pin2.write(angle2)
    print(f"Servo angle: {angle2}°")

print("Controls:")
print("  W: Move servo up (increase angle)")
print("  S: Move servo down (decrease angle)")
print("  Q: Quit")

# Main loop
try:
    while True:
        if keyboard.is_pressed('w'):
            move_servo1("up")
            time.sleep(delay_per_step)
        elif keyboard.is_pressed('s'):
            move_servo1("down")
            time.sleep(delay_per_step)

        elif keyboard.is_pressed('e'):
            move_servo2("up")
            time.sleep(delay_per_step)

        elif keyboard.is_pressed('d'):
            move_servo2("down")
            time.sleep(delay_per_step)

finally:
    board.exit()
