import tkinter as tk
window = tk.Tk()
window.title("Mp3 Player")
window.geometry("2000x2000")
tk.Label(window, text="Name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
name_entry = tk.Entry(window)
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(window, text="Email:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
email_entry = tk.Entry(window)
email_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Button(window, text="Sub").grid(row=2, column=0, columnspan=2, pady=10)

window.mainloop()
import pygame

pygame.mixer.init()
pygame.mixer.music.load("song.mp3")
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pass

