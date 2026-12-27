import arcade


WIDTH = 1000
HEIGHT = 600


class MainWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=True)
        self.background_color = arcade.color.WHITE

    def setup(self):
        pass

    def on_draw(self):
        self.clear()

        cx = self.width / 2
        cy = self.height / 2

        # Заголовок
        arcade.draw_text(
            "Яичный форсаж",
            cx,
            cy + 80,
            arcade.color.BLACK,
            font_size=40,
            anchor_x="center",
            anchor_y="center",
        )

        # Кнопка "Играть"
        btn_w, btn_h = 220, 70
        btn_y = cy - 40

        # Считаем границы прямоугольника
        left = cx - btn_w / 2
        right = cx + btn_w / 2
        bottom = btn_y - btn_h / 2
        top = btn_y + btn_h / 2

        arcade.draw_lrbt_rectangle_outline(
            left, right, bottom, top,
            arcade.color.BLACK,
            border_width=3,
        )
        arcade.draw_text(
            "Играть",
            cx,
            btn_y,
            arcade.color.BLACK,
            font_size=28,
            anchor_x="center",
            anchor_y="center",
        )


def main():
    game = MainWindow(WIDTH, HEIGHT, "Яичный форсаж")
    game.setup()
    arcade.run()


if __name__ == "__main__":
    main()