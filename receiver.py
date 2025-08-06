import zmq
import time
from pyfirmata2 import Arduino
import threading

# Connect to Arduino
board = Arduino('COM4')  # Update this to your port
servo_pin_right = board.get_pin('d:6:s')
servo_pin_left = board.get_pin('d:5:s')
servo_pin_base = board.get_pin('d:9:s')
servo_pin_grip = board.get_pin('d:2:s')

# Initial angles
angle_left = 120
angle_right = 60
angle_base = 94
angle_grip = 90
delay_per_step = 0.01
angle_step = 1

location = [45,144,180]
robot_state = "detecting"
color = ["","",""]


# ─────────── Servo Control Functions ───────────

def move_servos(target_angle, step_delay=0.02, step_size=1):
    global angle_left, angle_right

    # Clamp target
    target_angle = max(0, min(180, target_angle))
    target_left = target_angle
    target_right = 180 - target_angle

    step_direction_left = 1 if target_left > angle_left else -1
    step_direction_right = 1 if target_right > angle_right else -1

    # Move left servo
    for angle in range(angle_left, target_left + step_direction_left, step_direction_left):
        angle = max(0, min(180, angle))
        servo_pin_left.write(angle)
        time.sleep(step_delay)
    angle_left = target_left

    # Move right servo
    for angle in range(angle_right, target_right + step_direction_right, step_direction_right):
        angle = max(0, min(180, angle))
        servo_pin_right.write(angle)
        time.sleep(step_delay)
    angle_right = target_right

    print(f"MOVED TO → L: {angle_left}, R: {angle_right}")

def move_left_servo(target_angle, step_delay, step_size):
    global angle_left

    target_angle = max(0, min(180, target_angle))  # Clamp target angle
    step = step_size if target_angle > angle_left else -step_size

    while angle_left != target_angle:
        angle_left += step
        # Prevent overshooting
        if (step > 0 and angle_left > target_angle) or (step < 0 and angle_left < target_angle):
            angle_left = target_angle

        servo_pin_left.write(angle_left)
        print(f"LEFT: {angle_left}°")
        time.sleep(step_delay)


def move_right_servo(target_angle, step_delay, step_size):
    global angle_right

    target_angle = max(0, min(180, target_angle))  # Clamp target angle
    step = step_size if target_angle > angle_right else -step_size

    while angle_right != target_angle:
        angle_right += step
        # Prevent overshooting
        if (step > 0 and angle_right > target_angle) or (step < 0 and angle_right < target_angle):
            angle_right = target_angle

        servo_pin_right.write(angle_right)
        print(f"RIGHT: {angle_right}°")
        time.sleep(step_delay)



def rotate_to(target_angle, step_delay=0.02, step_size=1):
    global angle_base
    target_angle = max(0, min(180, target_angle))  # Clamp between 0-180
    step = step_size if target_angle > angle_base else -step_size

    for angle in range(angle_base, target_angle + step, step):
        angle = max(0, min(180, angle))  # Safety clamp
        board.digital[servo_pin_base].write(angle)
        time.sleep(step_delay)

    angle_base = target_angle
    print(f"ROTATED TO → {angle_base}")

def control_grip(direction):
    global angle_grip
    step_delay = 0.02
    step = 1

    if direction == "open":
        step = -step
        target_angle = 0
    elif direction == "close":
        step =step
        target_angle = 180

    for angle in range(angle_grip, target_angle + step, step):
        angle = max(0, min(180, angle))  # Safety clamp
        board.digital[servo_pin_base].write(angle)
        time.sleep(step_delay)


# ─────────── ZMQ Request Detection Thread ───────────
def zmq_detection_request():
    global color, robot_state
    context = zmq.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("tcp://localhost:5555")

    while True:
        if robot_state == "detecting":
            for i in range(3):
                rotate_to(location[i], 0.02, 1)
                time.sleep(0.5)

                socket.send_string("detect")
                reply = socket.recv_string()
                color[i] = reply
                print(f"🧠 Detected '{reply}' at location[{i}]")

            robot_state = "picking"
        time.sleep(0.1)

# ─────────── Start Thread ───────────

threading.Thread(target=zmq_detection_request, daemon=True).start()

# ─────────── Main Loop ───────────

try:
    while True:
        if robot_state == "picking":
            print("🎯 Color Map:", color)

            # RED
            for i in range(3):
                if color[i] == "red":
                    print("→ Picking red")
                    rotate_to(location[i], 0.02, 1)
                    control_grip("open")
                    move_servos(90, 0.02, 1)
                    control_grip("close")
                    move_servos(180, 0.02, 1)
                    rotate_to(0, 0.02, 1)
                    control_grip("open")
                time.sleep(0.5)    
            
            # GREEN
            for i in range(3):
                if color[i] == "green":
                    print("→ Picking green")
                    rotate_to(location[i], 0.02, 1)
                    control_grip("open")
                    move_servos(90, 0.02, 1)
                    control_grip("close")
                    move_servos(180, 0.02, 1)
                    rotate_to(0, 0.02, 1)
                    control_grip("open")
                time.sleep(0.5) 

            # BLUE
            for i in range(3):
                if color[i] == "blue":
                    print("→ Picking blue")
                    rotate_to(location[i], 0.02, 1)
                    control_grip("open")
                    move_servos(90, 0.02, 1)
                    control_grip("close")
                    move_servos(180, 0.02, 1)
                    rotate_to(0, 0.02, 1)
                    control_grip("open")
                time.sleep(0.5) 

            # After picking all colors
            robot_state = "done"  # or "detecting" if you want to repeat

        time.sleep(0.1)

except KeyboardInterrupt:
    print("⛔ Interrupted by user")

finally:
    board.exit()
    print("🚪 Board disconnected")
