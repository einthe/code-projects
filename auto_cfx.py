import pyautogui
import pygetwindow
import time
from pynput.keyboard import Key, Listener


mouse_positions = {'click_away' : (360, 125), 'menu' : (445, 125), 'filter' : (445, 150), 'jet' : (445, 175), 'crush' : (445, 200), 'noise' : (445, 225), 'pitch' : (445, 250), 'space' : (445, 275), 'dub echo' : (445, 300), 'sweep' : (445, 325), 'gate comp' : (445, 350)}

char_to_cfx = {'f' : 'filter', 'j' : 'jet', 'c' : 'crush', 'n' : 'noise', 'p' : 'pitch', 'd' : 'dub echo', 's' : 'sweep', 'g' : 'gate comp'}


def cfx_change_to(string):
    if pygetwindow.getActiveWindow().strip() == 'rekordbox':
        pyautogui.click(mouse_positions['menu'][0], mouse_positions['menu'][1])
        pyautogui.moveTo(mouse_positions[string][0], mouse_positions[string][1])
        time.sleep(0.1)
        pyautogui.click()
        

def on_press(key):
    pass

        
def on_release(key):
    if key == Key.esc:
        exit()
    elif key.char in char_to_cfx.keys():
        cfx_change_to(char_to_cfx[key.char])


with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()