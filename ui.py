from tkinter import Label, Button, Canvas
from image_utilities import rounded_image, resize_image_TK
import config
from controller import ViewState

class Ui:
    def __init__(self, tk_root):
        self.tk_root = tk_root
        self.create_ui()
        self.create_buttons()

    def create_ui(self):

        print("ui")
        self.tk_root.title("Flashcards by Tiger818")
        self.tk_root.minsize(width=450, height=550)
        self.tk_root.config(padx=10, pady=10, bg=config.COLOR2)
        
        self.tk_root.resizable(False, False)

        self.img1 = rounded_image(350, 450, radius=20, color=config.COLOR1)
        self.img2 = rounded_image(350, 450, radius=20, color=config.COLOR4)

        self.canvas = Canvas(width=350, height=450, bg=config.COLOR2, highlightthickness=0)
        self.canvas.grid(column=1, row=1, columnspan=2)

        self.canvas_bg = self.canvas.create_image(175, 225, image=self.img2)

        self.main_canvas = self.canvas.create_text(175,175, fill="White", font=config.FONT_MAIN)
        self.idiom = self.canvas.create_text(175,50,text=config.IDIOM_TO_LEARN, fill="White", font=config.FONT_IDIOM)

        self.sub_text_canvas = self.canvas.create_text(175,300, fill="White", font=config.FONT_SUB_TEXT)

        self.card_number = Label(bg=config.COLOR2, font=config.FONT_CARD_NUMBER, width=4)
        self.card_number.grid(column=0, row=0)

        learned_label = Label(text="Learned Words: ", bg=config.COLOR2, pady= 10, font=config.FONT_LEARNED)
        learned_label.grid(column=1, row=2, sticky="E")
        
        self.learned_number = Label( bg=config.COLOR2, pady= 10, font=config.FONT_LEARNED)
        self.learned_number.grid(column=2, row=2, sticky="W") 

    def create_buttons(self):

        self.img_undo = resize_image_TK("./assets/images/undo.png", 25, 25)
        self.img_correct = resize_image_TK("assets/images/correct.png", 35, 35) 
        self.img_remove = resize_image_TK("assets/images/remove.png", 35, 35)
        self.img_next = resize_image_TK("assets/images/next.png", 35, 35)
        
        self.learn_button = Button(image=self.img_correct)
        self.learn_button.config(bg= config.COLOR2, highlightthickness=0 , borderwidth=0, width=40, height=40)
        self.learn_button.grid(column=3, row=1, padx=7)

        self.to_learn_button = Button(image=self.img_remove)
        self.to_learn_button.config(bg= config.COLOR2, highlightthickness=0 , borderwidth=0, width=40, height=40)
        self.to_learn_button.grid(column=0, row=1, padx=7)

        self.turn_card_button = Button(image=self.img_undo, state="disabled")
        self.turn_card_button.config(bg= config.COLOR2, highlightthickness=0 , borderwidth=0, width=30, height=30)
        self.turn_card_button.grid(column=3, row=0)

    def render(self, viewstate: ViewState, card_number, learned_number):

        #canvas configs
        self.canvas.itemconfig(self.main_canvas, text= viewstate.main_text, font= config.FONT_MAIN.config(size= viewstate.main_size))
        self.canvas.itemconfig(self.sub_text_canvas, text= viewstate.sub_text)
        self.canvas.itemconfig(self.canvas_bg, image= viewstate.canvas_bg_img)
        self.canvas.itemconfig(self.idiom, text= viewstate.idiom_text)
        #labels

        self.card_number.config(text=f"{card_number}/{config.WORDS_BY_ROUND}")
        self.learned_number.config(text=learned_number)
