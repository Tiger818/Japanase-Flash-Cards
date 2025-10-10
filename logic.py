import config
import pandas as pd

idiom_data = pd.read_csv("assets\idiom_data\japanese.csv")

class Configurables:
    def __init__(self):
        pass

    def set_configurables(self, flashcard, card_word, learned_number, idiom, word_info, canvas_bg):
        self.canvas = flashcard
        self.card_word = card_word    
        self.learned_number = learned_number    
        self.idiom = idiom
        self.word_info = word_info
        self.canvas_bg = canvas_bg
        

class word:
    pass

class Card:
    def __init__(self):

        self.learned = 0
        self.number = 0
        data = self.get_words()
        self.word_iter = self.iter_words(data)
        self.next_card()
        self.side = "front" #or reverse 
        
    def set_ui_configs(self, ui):
        self.ui = ui

    def set_card_image(self, img1, img2):
        self.img1 = img1
        self.img2 = img2
        

    def show_info(self):

        print(self.number)
        print(self.word)
        print(self.romaji)
        print(self.translation)

    def next_card(self):

        new_word = next(self.word_iter)
        self.word = new_word[0]
        self.hiragana = new_word[1]
        self.romaji = new_word[2]
        self.translation = new_word[3]
        self.side = "reverse"
        #TODO fix it: poor redability
        if not self.number == 0:
            self.turn_card()

        self.number += 1
        
        

    def iter_words(self, data):

        for row in data.itertuples(index=False):
            yield row

    def get_words(self):

        if config.GAME_MODE == "Random":
            data = idiom_data.sample(config.WORDS_BY_ROUND)
        elif config.GAME_MODE == "Upper":
            data = idiom_data.head(100)
            data = data.sample(config.WORDS_BY_ROUND)
        return data

    def turn_card(self):
        if self.side == "front":
            self.learned += 1

            self.ui.canvas.itemconfig(self.ui.canvas_bg, image= self.img1)
            self.ui.canvas.itemconfig(self.ui.idiom, text= config.IDIOM_TRANSLATION)
            self.check_length_word()
            self.ui.canvas.itemconfig(self.ui.card_word, text = self.translation, font=(config.FONTNAME, self.font_size, "normal"))
            #TODO: (MAYBE) MOVE INCREASE LEARN CONTROL TO MAKE A FUNCTION WITH SINGLE RESPOSABILITY
            self.ui.learned_number.config(text= self.learned)
            self.ui.canvas.itemconfig(self.ui.word_info, text = self.romaji)
            self.side = "reverse"

        elif self.side == "reverse":
            
            self.ui.canvas.itemconfig(self.ui.canvas_bg, image= self.img2)
            self.ui.canvas.itemconfig(self.ui.idiom, text= config.IDIOM_TO_LEARN)
            #TODO CHECK LENGHT OF WORDS IN JAPANESE
            self.ui.canvas.itemconfig(self.ui.card_word, text = self.word, font=(config.FONTNAME, 70, "normal"))
            self.ui.learned_number.config(text= self.learned)
            self.ui.canvas.itemconfig(self.ui.word_info, text = self.hiragana)

            self.side = "front"

    def check_length_word(self):
        if len(self.translation) > 8:
            self.font_size = 20
        else:
            self.font_size = 70


        #TODO: CREATE A JSON FILE
        pass
