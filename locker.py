import ctypes
from sys import exit
from pynput import mouse, keyboard
from datetime import datetime
import cv2
import time
import os 


os.chdir(os.path.dirname(os.path.abspath(__file__)))


def on_press(key):
    if key == keyboard.Key.esc:
        exit()
    if key!='Key.esc':
            camerascreen()
            ctypes.windll.user32.LockWorkStation()
            exit()
    
def on_move(x, y):
        camerascreen()
        ctypes.windll.user32.LockWorkStation()
        exit()

def camerascreen():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()
    acum = datetime.now()
    timestamp = acum.strftime("%Y_%m_%d_%H_%M_%S")
    if ret:
        with open ("log.txt", "a", encoding="utf-8") as file:
            file.write(f"Intruder detected at {timestamp}\n")
        cv2.imshow("Captured", frame)
        cv2.imwrite(f"captured_image_{timestamp}.png", frame)
        cv2.waitKey(1)
        time.sleep(3)
    else:
        print('Failed to capture')
    cv2.destroyWindow("Captured")
    cam.release()
    
keylistener=keyboard.Listener(on_press=on_press)
mouselistener=mouse.Listener(on_move=on_move)
keylistener.start()
mouselistener.start()

keylistener.join()