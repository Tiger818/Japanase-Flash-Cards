
#COLORS 
COLOR1 = "#E2A16F"
COLOR2 = "#FFF0DD"
COLOR3 = "#D1D3D4"
COLOR4 = "#86B0BD"

IDIOM_TO_LEARN = "JAPANASE"
IDIOM_TRANSLATION = "ENGLISH"

WORDS_BY_ROUND = 25

GAME_MODE = "Random"

#FONTS
FONT_MAIN = None
FONT_IDIOM = None
FONT_SUB_TEXT = None
FONT_LEARNED = None
FONT_CARD_NUMBER = None

import tkinter.font as tkFont

def load_fonts(root):
    """Inicializa las fuentes después de crear Tk()"""
    global FONT_MAIN, FONT_IDIOM, FONT_SUB_TEXT, FONT_LEARNED, FONT_CARD_NUMBER

    FONT_MAIN = tkFont.Font(root=root, family="DejaVu Sans", size=70, weight="bold")
    FONT_IDIOM = tkFont.Font(root=root, family="DejaVu Sans", size=20, weight="bold", slant="italic")
    FONT_SUB_TEXT = tkFont.Font(root=root, family="DejaVu Sans", size=25, weight="bold")
    FONT_LEARNED = tkFont.Font(root=root, family="DejaVu Sans", size=18, weight="bold")
    FONT_CARD_NUMBER = tkFont.Font(root=root, family="DejaVu Sans", size=16, weight="bold")