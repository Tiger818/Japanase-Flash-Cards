from tkinter import *
from image_utilities import *
from config import *
import logic

card = logic.Card()

def create_ui():
    windows = Tk()
    windows.title("Flashcards by Tiger818")
    windows.minsize(width=450, height=550)
    windows.config(padx=10, pady=10, bg=COLOR2)
    windows.resizable(False, False)

    img1 = rounded_image(350, 450, radius=20, color=COLOR1)
    img2 = rounded_image(350, 450, radius=20, color=COLOR4)
    card.set_card_image(img1, img2)

    undo = resize_image_TK("./assets/images/undo.png", 25, 25)
    correct = resize_image_TK("assets\images\correct.png", 35, 35)
    remove = resize_image_TK("assets\images/remove.png", 35, 35)

    canvas = Canvas(width=350, height=450, bg=COLOR2, highlightthickness=0)
    canvas_bg = canvas.create_image(175, 225, image=img2)

    canvas.grid(column=1, row=1, columnspan=2)
    
    word= canvas.create_text(175,175,text=card.word, fill="White", font=(FONTNAME, 70, "bold"))
    idiom = canvas.create_text(175,50,text=IDIOM_TO_LEARN, fill="White", font=(FONTNAME, 15, "italic"))
    #TODO LOGIC CONFIG
    #canvas.itemconfig(japanese_word, text= )
    word_info = canvas.create_text(175,300,text=card.hiragana, fill="White", font=(FONTNAME, 25, "italic"))

    card_number = Label(text="1/25", bg=COLOR2, font=(FONTNAME, 16, "bold"))
    card_number.grid(column=0, row=0)

    learned_label = Label(text="Learned Words: ", bg=COLOR2, pady= 10, font=(FONTNAME, 18, "bold"))
    learned_label.grid(column=1, row=2, sticky="E")
    
    learned_number = Label(text=card.learned, bg=COLOR2, pady= 10, font=(FONTNAME, 18, "bold"))
    learned_number.grid(column=2, row=2, sticky="W") 

    learn_button = Button(image=correct, command= card.next_card)
    learn_button.config(bg= COLOR2, highlightthickness=0 , borderwidth=0, width=40, height=40)
    learn_button.grid(column=3, row=1, padx=7)

    to_learn_button = Button(image=remove, command= card.next_card)
    to_learn_button.config(bg= COLOR2, highlightthickness=0 , borderwidth=0, width=40, height=40)
    to_learn_button.grid(column=0, row=1, padx=7)

    turn_card_button = Button(image=undo, command=card.turn_card)
    turn_card_button.config(bg= COLOR2, highlightthickness=0 , borderwidth=0, width=30, height=30)
    turn_card_button.grid(column=3, row=0)

    ui_config = logic.Configurables()
    ui_config.set_configurables(canvas, word, learned_number, idiom, word_info, canvas_bg)
    card.set_ui_configs(ui_config)

    #TODO: reversed card

    windows.mainloop()


if __name__ == "__main__":
    create_ui()