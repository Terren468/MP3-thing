import pygame
from PIL import Image
import tkinter as tk

root= tk.TK()

pygame.mixer.init()

pygame.mixer.music.load("Tchaikovsky_1812_Overture_(Full_with_Cannons).mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
    im = Image.open ("1812.jpg")
    window = tk.Tk()
    window.geometry("300x200")
    btn = tk.Button(root, text="Click Me", command= on_click)
    btn.pack(pady=30)
    window.mainloop()

