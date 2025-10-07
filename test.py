from tkinter import Tk, Label
from tkinter import font

root = Tk()
custom_font = font.Font(family="DejaVu Sans", size=12)
label = Label(root, text="¡Bienvenido a Flashcards!", font=custom_font)
label.pack()
root.mainloop()