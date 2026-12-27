import arcade


class MainWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=True)
        self.background_color = arcade.color.WHITE

    def setup(self):
        pass

    def on_draw(self):
        self.clear()


def main():
    game = MainWindow(800, 600, "Яичный форсаж")
    game.setup()
    arcade.run()


if __name__ == "__main__":
    main()
