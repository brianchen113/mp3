import os
import tkinter as tk
import pygame
from PIL import Image, ImageTk

# Python is running from: GitHub\mp3\
# So we must manually point to the music folder
music_folder = r"c:\Users\brianc535\Documents\GitHub\music"

playlist = [
    {
        "title": "Dil Laga Liya Maine Tumse Pyaar Karke",
        "artist": "Alka Yagnik",
        "file": os.path.join(music_folder, "music1.mp3"),
        "art": os.path.join(music_folder, "music1.jpg")
    },
    {
        "title": "Kuch Kuch Hota Hai",
        "artist": "Shahrukh Khan",
        "file": os.path.join(music_folder, "music2.mp3"),
        "art": os.path.join(music_folder, "music2.jpg")
    },
    {
        "title": "Yeh Dua Hai Meri Rab Se",
        "artist": "Kumar Sanu",
        "file": os.path.join(music_folder, "music3.mp3"),
        "art": os.path.join(music_folder, "music3.jpg")
    }
]

def play():
    song = playlist[0]
    print("Loading:", song["file"])
    pygame.mixer.music.load(song["file"])
    pygame.mixer.music.play()

pygame.init()
pygame.mixer.init()
pygame.mixer.music.set_volume(0.5)

window = tk.Tk()
tk.Button(window, text="Play MP3", command=play).pack()
window.geometry("600x600")
window.title("Song Player")

window.mainloop()

print("File exists:", os.path.exists(os.path.join(music_folder, "music1.mp3")))