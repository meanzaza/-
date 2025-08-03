# receiver.py

import zmq
import time

# ─────────── Setup ZMQ Subscriber ───────────
context = zmq.Context()
socket = context.socket(zmq.SUB)

# Connect to the publisher's address
# Replace 'localhost' with the IP address of the machine running detect_and_send.py
# if it's on a different computer.
publisher_address = "tcp://localhost:5555"
print(f"Connecting to publisher at {publisher_address}...")
socket.connect(publisher_address)

# Subscribe to all messages (empty string)
# The publisher in your code doesn't use topics, so we subscribe to everything.
socket.setsockopt_string(zmq.SUBSCRIBE, "")

print("Waiting for messages...")

try:
    while True:
        # Wait for a message from the publisher
        message = socket.recv_string()
        print(f"Received command: {message}")

        # ─────────── Act on the received command ───────────
        if message == "move_to_red":
            # Add your logic here to handle the "move_to_red" command
            # For example, you could send a command to a robot, light up an LED, etc.
            print("Action: Initiating movement towards a red object.")
        
        elif message == "move_to_green":
            print("Action: Initiating movement towards a green object.")
            
        elif message == "move_to_blue":
            print("Action: Initiating movement towards a blue object.")

except KeyboardInterrupt:
    print("\nShutting down receiver.")

finally:
    # ─────────── Clean up ───────────
    socket.close()
    context.term()