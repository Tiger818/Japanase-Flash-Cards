import controller
import ui
import logic
import tkinter
import config

def main():
    tk_root = tkinter.Tk()
    config.load_fonts(tk_root)
    ui_components = ui.Ui(tk_root)
    deck = logic.Deck()
    game_control = controller.GameController(ui_components, deck)
    tk_root.mainloop()

if __name__ == "__main__":
    main()
    