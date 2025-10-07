from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk, ImageDraw
from config import *

def create_ui():
    windows = Tk()
    windows.title("Flashcards by Tiger818")
    windows.minsize(width=450, height=550)
    windows.config(padx=10, pady=10, bg=BEIGE)
    windows.resizable(False, False)


    undo = resize_image_TK("./assets/images/undo.png", 25, 25)
    correct = resize_image_TK("assets\images\correct.png", 35, 35)
    remove = resize_image_TK("assets\images/remove.png", 35, 35)

    curved_frame = ttk.Frame()
    flashcard = Canvas(width=350, height=450, bg=BEIGE, highlightthickness=0)
    img = rounded_image(350, 450, radius=20, color="#E2A16F")
    flashcard.create_image(175, 225, image=img)

    flashcard.grid(column=1, row=1, columnspan=2)
    japanese_word = flashcard.create_text(175,175,text="何", fill="White", font=(FONTNAME, 70, "bold"))
    idiom = flashcard.create_text(175,50,text="JAPANESE", fill="White", font=(FONTNAME, 15, "italic"))
    #TODO LOGIC CONFIG
    #flashcard.itemconfig(japanese_word, text= )
    hiragana_version = flashcard.create_text(175,300,text="なに", fill="White", font=(FONTNAME, 25, "italic"))

    card_number = Label(text="1/25", bg=BEIGE, font=(FONTNAME, 16, "bold"))
    card_number.grid(column=0, row=0)

    corrects_label = Label(text="Learned Words: ", bg=BEIGE, pady= 10, font=(FONTNAME, 18, "bold"))
    corrects_label.grid(column=1, row=2, sticky="E")
    
    incorrects_label = Label(text="0", bg=BEIGE, pady= 10, font=(FONTNAME, 18, "bold"))
    incorrects_label.grid(column=2, row=2, sticky="W")

    learn_button = Button(image=correct, bg= BEIGE, highlightthickness=0 , borderwidth=0, width=40, height=40)
    learn_button.grid(column=3, row=1, padx=7)

    to_learn_button = Button(image=remove, bg= BEIGE, highlightthickness=0 , borderwidth=0, width=40, height=40)
    to_learn_button.grid(column=0, row=1, padx=7)

    turn_card_button = Button(image=undo, bg= BEIGE, highlightthickness=0 , borderwidth=0, width=30, height=30)
    turn_card_button.grid(column=3, row=0)

    #TODO: reversed card

    windows.mainloop()


def resize_image_TK(file, *size):
    name_img = Image.open(file)
    name_img = name_img.resize(size)
    result = ImageTk.PhotoImage(name_img)
    return result

def rounded_image(width, height, radius, color="#4CAF50"):
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, width, height), radius=radius, fill=color)
    return ImageTk.PhotoImage(image)


if __name__ == "__main__":
    create_ui()