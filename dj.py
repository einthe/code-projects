from pygame.mixer import *
from pynput.keyboard import Key, Listener

hold = False

mute = False

init()

song1 = Sound('boom.wav')
song2 = Sound('block.wav')
song3 = Sound('airhorn.wav')
song4 = Sound('fus-ro-dah.wav')
song5 = Sound('bruh.wav')
song6 = Sound('loser-horn.wav')
song7 = Sound('mario-coin.wav')
song8 = Sound('mario-jump.wav')
song9 = Sound('mario-yeahoo.wav')

songs = {'1' : song1, '2' : song2, '3' : song3, '4' : song4, '5' : song5, '6' : song6, '7'  : song7, '8' : song8, '9' : song9}


def play(song, songs=songs):
    stop()
    songs[song].play()
    

def on_press(key):
    global hold
    global mute
    try: k = key.char
    except: k = key.name

    if hold:
        return

    if k == 'f2':
        mute = not mute

    if mute:
        stop()
        return
    else:
        if k == 's':
            stop()
        elif k == 'f':
            fadeout(2000)
        elif k in [str(i) for i in range(1,10)]:
            play(k)

    hold = True


def on_release(key):
    global hold
    if key == Key.esc:
        return False

    hold = False


with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()