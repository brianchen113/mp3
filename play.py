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

def play():
    pygame.mixer.music.load("music1.mp3")
    pygame.mixer.music.play()
    pygame.mixer.music.load("music2.mp3")
    pygame.mixer.music.play()
    pygame.mixer.music.load("music3.mp3")
    pygame.mixer.music.play()
    

pygame.init()
pygame.mixer.init()
pygame.mixer.music.set_volume(0.5)

window = tk.Tk()
tk.Button(window, text="Play MP3", command=play).pack()
window.geometry("600x600")
window.title("Song Player")


window.mainloop()
