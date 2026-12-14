import pygame
from PIL import Image

pygame.mixer.init()

pygame.mixer.music.load("Tchaikovsky_1812_Overture_(Full_with_Cannons).mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
