import config
import pandas as pd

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
        
class WordRepository:
    def __init__(self):
        self.all_words = pd.read_csv("assets\idiom_data\japanese.csv")

class Deck:
    """
    A class representing a deck of flash cards.

    This class is intended to manage a collection of flash cards, providing
    functionality for adding, removing, shuffling, and retrieving cards for study.

    Attributes:
        (To be defined based on implementation details.)

    Methods:
        (To be defined based on implementation details.)
    """
    def __init__(self):
        self.deck = self.get_words()
        self.generator = self.iter_words(self.deck)

    def get_words(self):
        
        word_repo = WordRepository()
        if config.GAME_MODE == "Random":
            chosen_words = word_repo.all_words.sample(config.WORDS_BY_ROUND)
        elif config.GAME_MODE == "Upper":
            head_words = word_repo.all_words.head(100)
            chosen_words = head_words.sample(config.WORDS_BY_ROUND)
        return chosen_words
        
    def iter_words(self, deck):
        """Make a deck a generator object that return row by row with 
        the methods next()

        Args:
            deck (_type_): _description_

        Yields:
            tuple: word info, row by row, ()
        """

        for row in deck.itertuples(index=False):
            yield row

    def next_card(self):
        row = next(self.generator)
        return Word(row)
        

class LearningProgress:
    """
    A class to track and manage the user's learning progress within the flash cards application.

    This class is intended to store information about the user's progress, such as completed cards,
    accuracy, and other relevant metrics to help monitor and improve learning outcomes.

    Attributes:
        (To be defined based on implementation requirements)

    Methods:
        (To be defined based on implementation requirements)
    """
    pass

class CardViewState:
    """
    Represents the state of a card view in the flash cards application.

    This class can be extended to include properties and methods that manage
    the current state of a card being viewed, such as whether the card is
    flipped, marked as known/unknown, or other UI-related states.
    """
    pass

class Word:
    """
    A class representing a word entity for use in flash card applications.

    This class can be extended to include attributes such as the word itself,
    its meaning, language, usage examples, and other relevant metadata.
    """

    def __init__(self,row):
        (self._, self.kanji, self.english, self.hiragana, self.romaji ) = row


    pass

class Card:
    def __init__(self):

        self.learned = 0
        self.number = 0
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
