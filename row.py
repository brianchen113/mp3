import os
import tkinter as tk
from tkinter import ttk
import pygame
from PIL import Image, ImageTk

# -----------------------------
# Setup paths
# -----------------------------
BASE = os.path.dirname(os.path.abspath(__file__))
MUSIC_DIR = os.path.join(BASE, "music")   # your folder named "music"

# -----------------------------
# Playlist data structure
# -----------------------------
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

current_index = 0

# -----------------------------
# Pygame setup
# -----------------------------
pygame.init()
pygame.mixer.init()
pygame.mixer.music.set_volume(0.5)

# -----------------------------
# Tkinter window
# -----------------------------
window = tk.Tk()
window.title("Music Player")
window.geometry("600x600")

# Album art display
album_label = tk.Label(window)
album_label.pack(pady=20)

# Song info label
info_label = tk.Label(window, text="", font=("Arial", 16))
info_label.pack(pady=10)

# -----------------------------
# Functions
# -----------------------------
def load_album_art(image_name):
    """Load and display album art."""
    path = os.path.join(MUSIC_DIR, image_name)
    img = Image.open(path)
    img = img.resize((300, 300))
    img_tk = ImageTk.PhotoImage(img)
    album_label.config(image=img_tk)
    album_label.image = img_tk  # prevent garbage collection


def play_song(index):
    """Play a song by index."""
    global current_index
    current_index = index

    track = playlist[index]
    song_path = os.path.join(MUSIC_DIR, track["file"])

    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()

    info_label.config(text=f"{track['title']} - {track['artist']}")
    load_album_art(track["art"])


def next_song():
    """Skip to next song."""
    global current_index
    current_index = (current_index + 1) % len(playlist)
    play_song(current_index)


# -----------------------------
# Playlist buttons
# -----------------------------
tk.Label(window, text="Select a Song:", font=("Arial", 14)).pack()

for i, track in enumerate(playlist):
    ttk.Button(
        window,
        text=track["title"],
        command=lambda idx=i: play_song(idx)
    ).pack(pady=5)

# -----------------------------
# Control buttons
# -----------------------------
ttk.Button(window, text="Next Song", command=next_song).pack(pady=20)

# -----------------------------
# Run window
# -----------------------------
window.mainloop()