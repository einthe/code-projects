import pyautogui
from pynput.keyboard import Key, Listener
        

def on_press(key):
    pass

        
def on_release(key):
    if key == Key.esc:
        exit()
    else:
        x, y = pyautogui.position()
        print(str(key) + ": " + str(x) + ", " + str(y))


with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
