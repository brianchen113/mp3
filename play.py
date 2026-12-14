import os
import tkinter as tk
import pygame
from PIL import Image, ImageTk

playlist = [
    {
    "title" == "Dil Laga Liya Maine Tumse Pyaar Karke",
    "artist" == "Alka Yagnik",
    "file" == "music1.mp3",
    "art" == "music1.jpg"
    },
    {
    "title" == "Kuch Kuch Hota Hai",
    "artist" == "Shahrukh Khan",
    "file" == "music2.mp3",
    "art" == "music2.jpg"
    },
    {
    "title" == "Yeh Dua Hai Meri Rab Se",
    "artist" == "Kumar Sanu",
    "file" == "music3.mp3",
    "art" == "music3.jpg"
    }


]
pygame.init()
pygame.mixer.init()
pygame.mixer.music.set_volume(0.5)

window = tk.Tk()
window.geometry("600x600")
window.title("Song Player")


window.mainloop()

