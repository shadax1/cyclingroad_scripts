import os, random
from manim import *

def get_color(x):
    value = float(x.strip('%')) / 100
    color = interpolate(PURE_RED, PURE_GREEN, value)
    return color

class table_friend_egg(Scene):
    def construct(self):
        font_size = 34
        table_friendship_content = [["4.00%", "27.60%", "68.40%", "0.00%", "0.00%"],
                                    ["4.80%", "28.70%", "18.50%", "48.00%", "0.00%"],
                                    ["3.40%", "25.40%", "10.20%", "61.00%", "0.00%"],
                                    ["4.70%", "29.60%", "0.00%", "65.70%", "0.00%"],
                                    ["3.40%", "28.70%", "0.00%", "67.90%", "0.00%"],
                                    ["4.90%", "28.70%", "0.00%", "65.00%", "1.40%"]]

        table_friendship = Table(
            table_friendship_content,
            element_to_mobject=lambda x: Text(x, font="Ubuntu", font_size=font_size, color=get_color(x)),
            row_labels=[Text("1 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("2 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("3 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("4 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("5 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("6 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE)],
            col_labels=[Text("Bonked", font="Ubuntu", font_size=font_size, color=RED),
                        Text("Pokenav", font="Ubuntu", font_size=font_size, color=RED),
                        Text("0 lag", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("1 lag", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("2 lag", font="Ubuntu", font_size=font_size, color=BLUE)],
            top_left_entry=Text("FRIENDSHIP", font="Ubuntu", font_size=font_size, color=PINK),
            v_buff=0.7, h_buff=0.5,
            include_outer_lines=True)

        font_size = 52
        table_friendship_small = Table(
            [["48.00%", "0.00%"],
             ["61.00%", "0.00%"],
             ["65.70%", "0.00%"],
             ["67.90%", "0.00%"],
             ["65.00%", "1.40%"]],
            element_to_mobject=lambda x: Text(x, font="Ubuntu", font_size=font_size, color=get_color(x)),
            row_labels=[Text("2 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("3 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("4 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("5 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("6 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE)],
            col_labels=[Text("1 lag", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("2 lag", font="Ubuntu", font_size=font_size, color=BLUE)],
            top_left_entry=Text("FRIENDSHIP", font="Ubuntu", font_size=font_size, color=PINK),
            v_buff=0.7, h_buff=0.7,
            include_outer_lines=True)


        table_egg_content = [["5.70%", "21.60%", "72.70%", "0.00%", "0.00%"],
                             ["4.60%", "28.70%", "66.70%", "0.00%", "0.00%"],
                             ["4.90%", "28.20%", "66.90%", "0.00%", "0.00%"],
                             ["6.20%", "26.30%", "0.00%", "67.50%", "0.00%"],
                             ["4.90%", "26.50%", "0.00%", "68.60%", "0.00%"],
                             ["4.80%", "23.60%", "0.00%", "71.60%", "0.00%"]]

        font_size = 34
        table_egg = Table(
            table_egg_content,
            element_to_mobject=lambda x: Text(x, font="Ubuntu", font_size=font_size, color=get_color(x)),
            row_labels=[Text("1 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("2 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("3 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("4 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("5 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("6 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE)],
            col_labels=[Text("Bonked", font="Ubuntu", font_size=font_size, color=RED),
                        Text("Pokenav", font="Ubuntu", font_size=font_size, color=RED),
                        Text("0 lag", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("1 lag", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("2 lag", font="Ubuntu", font_size=font_size, color=BLUE)],
            top_left_entry=Text("EGG", font="Ubuntu", font_size=font_size, color=PINK),
            v_buff=0.7, h_buff=0.5,
            include_outer_lines=True)

        font_size = 52
        table_egg_small = Table(
            [["67.50%"],
             ["68.60%"],
             ["71.60%"]],
            element_to_mobject=lambda x: Text(x, font="Ubuntu", font_size=font_size, color=get_color(x)),
            row_labels=[Text("4 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("5 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("6 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE)],
            col_labels=[Text("1 lag", font="Ubuntu", font_size=font_size, color=BLUE)],
            top_left_entry=Text("EGG", font="Ubuntu", font_size=font_size, color=PINK),
            v_buff=0.7, h_buff=0.7,
            include_outer_lines=True)

        self.play(Write(table_friendship), run_time = 1.5)
        self.wait()
        self.play(ReplacementTransform(table_friendship, table_friendship_small), run_time = 1.0)
        self.wait()
        self.play(FadeOut(table_friendship_small))

        self.play(Write(table_egg), run_time = 1.5)
        self.wait()
        self.play(ReplacementTransform(table_egg, table_egg_small), run_time = 1.0)
        self.wait()
        self.play(FadeOut(table_egg_small))

class table_summary(Scene):
    def construct(self):
        font_size = 58
        table_summary_content = [["0 lag", "1 lag", "1 lag / 2 lag"],
                                 ["0 lag", "0 lag", "1 lag / 0 lag"]]
        table_summary = Table(
            table_summary_content,
            element_to_mobject=lambda x: Text(x, font="Ubuntu", font_size=font_size),
            row_labels=[Text("Friendship", font="Ubuntu", font_size=font_size, color=TEAL),
                        Text("Egg", font="Ubuntu", font_size=font_size, color=TEAL)],
            col_labels=[Text("9.15", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("9.16", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("9.18", font="Ubuntu", font_size=font_size, color=BLUE)],
            v_buff=0.65, h_buff=0.65)

        self.play(table_summary.create(), run_time = 1.5)
        self.wait()
        self.play(FadeOut(table_summary))

class table_both(Scene):
    def construct(self):
        font_size = 34
        table_both_content = [["4.10%", "27.50%", "68.40%", "0.00%", "0.00%", "0.00%"],
                          ["4.80%", "25.00%", "14.50%", "55.70%", "0.00%", "0.00%"],
                          ["5.40%", "22.30%", "10.80%", "61.50%", "0.00%", "0.00%"],
                          ["4.30%", "29.00%", "0.00%", "0.00%", "66.70%", "0.00%"],
                          ["3.70%", "26.60%", "0.00%", "0.00%", "69.70%", "0.00%"],
                          ["3.40%", "25.80%", "0.00%", "0.00%", "70.10%", "0.70%"]]

        table_both = Table(
            table_both_content,
            element_to_mobject=lambda x: Text(x, font="Ubuntu", font_size=font_size, color=get_color(x)),
            row_labels=[Text("1 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("2 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("3 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("4 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("5 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("6 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE)],
            col_labels=[Text("Bonked", font="Ubuntu", font_size=font_size, color=RED),
                        Text("Pokenav", font="Ubuntu", font_size=font_size, color=RED),
                        Text("0 lag", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("1 lag", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("2 lag", font="Ubuntu", font_size=font_size, color=BLUE),
                        Text("3 lag", font="Ubuntu", font_size=font_size, color=BLUE)],
            top_left_entry=Text("BOTH", font="Ubuntu", font_size=font_size, color=PINK),
            v_buff=0.7, h_buff=0.3,
            include_outer_lines=True)

        font_size = 52
        table_both_small = Table(
            [["0.70%"]],
            element_to_mobject=lambda x: Text(x, font="Ubuntu", font_size=font_size, color=get_color(x)),
            row_labels=[Text("6 Pokemon", font="Ubuntu", font_size=font_size, color=BLUE)],
            col_labels=[Text("3 lag", font="Ubuntu", font_size=font_size, color=BLUE)],
            top_left_entry=Text("BOTH", font="Ubuntu", font_size=font_size, color=PINK),
            v_buff=0.7, h_buff=0.7,
            include_outer_lines=True)

        self.play(Write(table_both), run_time = 1.5)
        self.wait()
        self.play(ReplacementTransform(table_both, table_both_small), run_time = 1.0)
        self.wait()
        self.play(FadeOut(table_both_small))
