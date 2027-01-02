import arcade
from arcade.gui import UIManager, UIFlatButton, UIBoxLayout, UIAnchorLayout, UILabel


WIDTH = 1000
HEIGHT = 600


class MainWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=True)
        self.background_color = arcade.color.WHITE

        self.manager = UIManager()
        self.manager.enable()

        self.anchor_layout = UIAnchorLayout()  # Центрирует виджеты
        self.box_layout = UIBoxLayout(vertical=True, space_between=10)  # Вертикальный стек

        # Добавим все виджеты в box, потом box в anchor
        self.setup_widgets()  # Функция ниже

        self.anchor_layout.add(self.box_layout)  # Box в anchor
        self.manager.add(self.anchor_layout)  # Всё в manager

    def setup_widgets(self):
        game_name = UILabel(text="Яичный форсаж",
                            font_size=40,
                            text_color=arcade.color.BLACK,
                            width=500,
                            align="center"
        )
        self.box_layout.add(game_name)

        play_button = UIFlatButton(text="Играть",
                                   width=400,
                                   style={
                                       "normal": UIFlatButton.UIStyle(
                                           font_size=30,
                                           font_color=arcade.color.BLACK,
                                           bg=arcade.color.RED,
                                           border_width=3,
                                           border=arcade.color.BLACK,
                                       ),
                                       "hover": UIFlatButton.UIStyle(
                                           font_size=30,
                                           font_color=arcade.color.BLACK,
                                           bg=arcade.color.LIGHT_GRAY,
                                           border_width=3,
                                           border=arcade.color.BLACK,
                                       ),
                                       "press": UIFlatButton.UIStyle(
                                           font_size=30,
                                           font_color=arcade.color.WHITE,
                                           bg=arcade.color.DARK_RED,
                                           border_width=3,
                                           border=arcade.color.BLACK,
                                       ),
                                   },
        )
        self.box_layout.add(play_button)

        quit_button = UIFlatButton(text="Выйти",
                                   width=400,
                                   style={
                                       "normal": UIFlatButton.UIStyle(
                                           font_size=30,
                                           font_color=arcade.color.BLACK,
                                           bg=arcade.color.RED,
                                           border_width=3,
                                           border=arcade.color.BLACK,
                                       ),
                                       "hover": UIFlatButton.UIStyle(
                                           font_size=30,
                                           font_color=arcade.color.BLACK,
                                           bg=arcade.color.LIGHT_GRAY,
                                           border_width=3,
                                           border=arcade.color.BLACK,
                                       ),
                                       "press": UIFlatButton.UIStyle(
                                           font_size=30,
                                           font_color=arcade.color.WHITE,
                                           bg=arcade.color.DARK_RED,
                                           border_width=3,
                                           border=arcade.color.BLACK,
                                       ),
                                   },
                                   )
        quit_button.on_click = self.quit_from_game
        self.box_layout.add(quit_button)

    def quit_from_game(self, event=None):
        arcade.exit()

    def setup(self):
        pass

    def on_draw(self):
        self.clear()
        self.manager.draw()


def main():
    game = MainWindow(WIDTH, HEIGHT, "Яичный форсаж")
    game.setup()
    arcade.run()


if __name__ == "__main__":
    main()