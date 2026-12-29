from pynput import keyboard
import os
import subprocess
import time
from pynput.keyboard import Key, Controller

COMBINATIONS = [
    {keyboard.Key.insert}
    ]

current = set()

def execute(): 
    os.system('TASKKILL /F /IM spotify.exe')
    os.system('spotify.exe')
    time.sleep(0.8)
    Controller().press(' ')
    Controller().release(' ')
    time.sleep(0.1)
    Controller().press(Key.alt)
    Controller().press(Key.tab)
    Controller().release(Key.alt)
    Controller().release(Key.tab)
    print('Detected hotkey')

def on_press(key):
    if any([key in COMBO for COMBO in COMBINATIONS]):
        current.add(key)
        if any(all(k in current for k in COMBO) for COMBO in COMBINATIONS):
            execute()

def on_release(key):
    if any([key in COMBO for COMBO in COMBINATIONS]):
        current.remove(key)

with keyboard.Listener(on_press, on_release) as listener:
    listener.join()