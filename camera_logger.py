import cv2 as cv
import numpy as np
from datetime import datetime
import shutil
import time
import os
import sys
import select
import termios
import tty

# old camera logger python script, new updated script will be posted soon!

def has_enough_space(min_gb=2.0):
    usage = shutil.disk_usage(output_folder)
    free_gb = usage.free / (1024**3)
    return free_gb > min_gb

# Makes loop end if keystroke q detected (turns to false)
running = True

# filepath to save videos
output_folder = os.path.expanduser('/home/harpcam/harp/videos')
os.makedirs(output_folder, exist_ok=True)

# timestamp to mark video dates
timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
output_path = os.path.join(output_folder, f"capture_{timestamp}.mp4")

# specify recording time in seconds
record_seconds = 60

# camera recording object
cap = cv.VideoCapture(0, cv.CAP_V4L2)
if not cap.isOpened():
    print("Cannot open Camera. Check permission or device index.")
    exit()

# camera specifications
width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
fps = 30.0

fourcc = cv.VideoWriter_fourcc(*"mp4v")

# terminal configuration to read single keypresses instantly without requiring enter
fd = sys.stdin.fileno()
old_settings = termios.tcgetattr(fd)
tty.setcbreak(fd)

# Records 5 min continuous video segments until it reach storage limit
try:
    while has_enough_space() and running:
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        output_path = os.path.join(output_folder, f"capture_{timestamp}.mp4")
        out = cv.VideoWriter(output_path, fourcc, fps, (width, height))
        start_time = time.time()
        print(f"Recording for {record_seconds} seconds...")
      
            ret, frame = cap.read()
            
            out.write(frame)
                        
            elapsed_time = time.time() - start_time
            if cv.waitKey(1) & 0xFF == ord('q') or select.select([sys.stdin], [], [], 0)[0]:
                key = sys.stdin.read(1)
                if key == 'q':
                    running = False
                    break
            if elapsed_time >= record_seconds:
                break
                
        out.release()
        print(f"Video saved successfully to: {output_path}")
finally:
    # resets keyboard and releases camera resources
    termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    cap.release()
    out.release()
    cv.destroyAllWindows()
