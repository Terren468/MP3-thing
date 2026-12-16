import pygame
from PIL import Image
import tkinter as tk

with Image.open("1812.jpg") as im:
    im.show()


pygame.mixer.init()

pygame.mixer.music.load("Tchaikovsky_1812_Overture_(Full_with_Cannons).mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
    window = tk.Tk()
    window.geometry("300x200")

    window.mainloop()

