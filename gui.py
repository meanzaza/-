import tkinter as tk
import subprocess

def run_scripts():
    # Run both Python files
    subprocess.Popen(['python', r'C:\innovedex\receiver.py'])
    subprocess.Popen(['python', r'C:\innovedex\sender.py'])

# GUI setup
root = tk.Tk()
root.title("Start")
root.geometry("300x150")

# Button to run scripts
run_button = tk.Button(root, text="Start", command=run_scripts, font=("Arial", 14))
run_button.pack(pady=40)

root.mainloop()

#pizza 488 baht