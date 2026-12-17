import os
import tkinter as tk
import pygame
from PIL import Image, ImageTk

folder = os.path.dirname(os.path.abspath(__file__))
mp3path = os.path.join(folder, "music1.mp3")

playlist = [
    {
    "title": "Dil Laga Liya Maine Tumse Pyaar Karke",
    "artist": "Alka Yagnik",
    "file": "music1.mp3",
    "art": "music1.jpg"
    },
    {
    "title": "Kuch Kuch Hota Hai",
    "artist": "Shahrukh Khan",
    "file": "music2.mp3",
    "art": "music2.jpg"
    },
    {
    "title": "Yeh Dua Hai Meri Rab Se",
    "artist": "Kumar Sanu",
    "file": "music3.mp3",
    "art": "music3.jpg"
    }
]
zero = 0


    
def play():
    song_path = os.path.join(folder, "music", "music1.mp3")
    art_path  = os.path.join(folder, "music", "music1.jpg")
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()

def playtwo():
    song_path = os.path.join(folder, "music", "music2.mp3")
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()
def playthree():
    song_path = os.path.join(folder, "music", "music3.mp3")
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()

def skip():
    print(zero)
    if zero == 1:
        playtwo()
    if zero == 2:
        playthree()
    if zero == 3:
        play()





pygame.init()
pygame.mixer.init()
pygame.mixer.music.set_volume(0.5)

window = tk.Tk()
window.geometry("600x600")
window.title("Song Player")
tk.Button(window, text="Dil Laga Liya Maine Tumse Pyaar Karke - Alka Yagnik", command=play,).pack()
tk.Button(window, text="Kuch Kuch Hota Hai - Shahrukh Khan", command=playtwo).pack()
tk.Button(window, text="Yeh Dua Hai Meri Rab Se - Kumar Sanu", command=playthree).pack()
tk.Button(window, text="Skip Song", command=skip).pack()
window.mainloop()


