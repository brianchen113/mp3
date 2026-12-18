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
zero = []
window = tk.Tk()
window.geometry("600x600")
window.title("Song Player")
label = tk.Label(window)
label.pack()
def art(x):
    path = os.path.join(folder, "music", x)
    img = Image.open(path)
    img = img.resize((300, 300))
    photo = ImageTk.PhotoImage(img)
    label.image = photo
    label.config(image=photo)

def play():
    zero.append("hi")
    song_path = os.path.join(folder, "music", "music1.mp3")
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()
    art("music1.jpg")
    print(playlist[0])

def playtwo():
    zero.append("hip")
    song_path = os.path.join(folder, "music", "music2.mp3")
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()
    art("music2.jpg")
    print(playlist[1])

def playthree():
    zero.append("hill")
    song_path = os.path.join(folder, "music", "music3.mp3")
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()
    art("music3.jpg")
    print(playlist[2])

def skip():
    lastzero = zero[-1] 
    if lastzero == "hi":
        playtwo()
    if lastzero == "hip":
        playthree()
    if lastzero == "hill":
        play()  

pygame.init()
pygame.mixer.init()
pygame.mixer.music.set_volume(1)
tk.Button(window, text="Dil Laga Liya Maine Tumse Pyaar Karke - Alka Yagnik", command=play).pack()
tk.Button(window, text="Kuch Kuch Hota Hai - Shahrukh Khan", command=playtwo).pack()
tk.Button(window, text="Yeh Dua Hai Meri Rab Se - Kumar Sanu", command=playthree,).pack()
tk.Button(window, text="Skip Song", command=skip).pack()
window.mainloop()


