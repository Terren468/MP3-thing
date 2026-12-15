import pygame
from PIL import Image
import tkinter as tk



pygame.mixer.init()

pygame.mixer.music.load("Tchaikovsky_1812_Overture_(Full_with_Cannons).mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
    window = tk.Tk()
    window.geometry("300x200")

    button_row = tk.Frame(window)
    button_row.pack(pady=10)

    window = tk.Tk()
    window.title("Sign Up")

    tk.Label(window, text="Name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
    name_entry = tk.Entry(window)
    name_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(window, text="Email:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
    email_entry = tk.Entry(window)
    email_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Button(window, text="Submit").grid(row=2, column=0, columnspan=2, pady=10)


    tk.Button(button_row, text="OK").pack(side="left", padx=5)
    tk.Button(button_row, text="Cancel").pack(side="left", padx=5)
    window.columnconfigure(1, weight=1)   # column 1 grows when the window grows
    name_entry.grid(row=0, column=1, sticky="ew")   # and the entry stretches to fill it



    window.mainloop()

