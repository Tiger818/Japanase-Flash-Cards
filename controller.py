import tkinter.font as tkFont
import config

class GameController():
    def __init__(self, ui_components, deck):

        #UI
        self.ui_components = ui_components
        #LOGIC
        self.deck = deck

        #COUNTERS AND CONTROLLERS
        self.learned_number = 0
        self.card_number = 1
        self.next_button = False

        #SET BUTTONS
        self.bind_events()

        #GET AND RENDER CARD
        word = self.deck.next_card()
        self.actual_state = ViewState(word, self.ui_components)
        self.ui_components.render(self.actual_state, self.card_number, self.learned_number)

    def bind_events(self):
        self.ui_components.learn_button.config(command= self.on_mark_learned)
        self.ui_components.to_learn_button.config(command= self.on_skip_word)
        self.ui_components.turn_card_button.config(command= self.on_flip_card)

    def on_mark_learned(self):
        if not self.next_button:    
            self.actual_state.flip_view()
            self.learned_number += 1
            self.ui_components.render(self.actual_state, self.card_number, self.learned_number)
            self.ui_components.turn_card_button.config(state="normal")
            self.ui_components.to_learn_button.config(state="disabled")
            self.ui_components.learn_button.config(image= self.ui_components.img_next)
            self.next_button = True
        else:
            self.actual_state.flip_view()
            word = self.deck.next_card()
            self.card_number += 1
            self.actual_state = ViewState(word, self.ui_components)
            self.ui_components.render(self.actual_state, self.card_number, self.learned_number)
            self.actual_state.reset_view() 
            self.ui_components.to_learn_button.config(state="normal")
            self.ui_components.turn_card_button.config(state= "disabled")
            self.ui_components.learn_button.config(image= self.ui_components.img_correct)
            self.next_button = False    

    def on_skip_word(self):
        self.actual_state.flip_view()
        self.ui_components.render(self.actual_state, self.card_number, self.learned_number)
        self.ui_components.turn_card_button.config(state="normal")
        self.ui_components.to_learn_button.config(state="disabled")
        self.ui_components.learn_button.config(image= self.ui_components.img_next)
        self.next_button = True

    def on_flip_card(self):
        self.actual_state.flip_view()
        self.ui_components.render(self.actual_state, self.card_number, self.learned_number)

class ViewState():
    def __init__(self, word, ui_components):
        #UI
        self.ui_components = ui_components
        #LOGIC
        self.actual_word = word
        #CURRENT SIDE OF THE CARD
        self.side = "front"
        #CARD VARIABLES
        self.set_images(ui_components.img1, ui_components.img2)

        self.main_text = self.actual_word.kanji
        self.main_size = self.calculate_font_size(self.main_text ,config.FONT_MAIN)

        self.sub_text = self.actual_word.hiragana
        self.canvas_bg_img = self.img1
        self.idiom_text = config.IDIOM_TO_LEARN

    def calculate_font_size(self, word, font, initial_size = 70):

        temp_font = font
        font_size = initial_size
        
        max_width = 220
        while temp_font.measure(word) > max_width and font_size > 10:
            font_size -= 2
            temp_font = tkFont.Font(size=font_size)
        return font_size

    def set_images(self, img1, img2):
        
        self.img1 = img1
        self.img2 = img2

    def flip_view(self):
        
        if self.side == "front":
            self.side = "reverse"
            self.main_text = self.actual_word.english
            self.main_size = self.calculate_font_size(self.main_text ,config.FONT_MAIN)
            self.sub_text = self.actual_word.romaji
            self.canvas_bg_img = self.img2
            self.idiom_text = config.IDIOM_TRANSLATION

        elif self.side == "reverse":
            self.side = "front"
            self.main_text = self.actual_word.kanji
            self.main_size = self.calculate_font_size(self.main_text, config.FONT_MAIN)
            self.sub_text = self.actual_word.hiragana
            self.canvas_bg_img = self.img1
            self.idiom_text = config.IDIOM_TO_LEARN

    def reset_view(self):
        """Vuelve la carta a su lado japonés (front)."""
        self.side = "front"
        self.main_text = self.actual_word.kanji
        self.main_size = self.calculate_font_size(self.main_text, config.FONT_MAIN)
        self.sub_text = self.actual_word.hiragana
        self.canvas_bg_img = self.img1
        self.idiom_text = config.IDIOM_TO_LEARN




