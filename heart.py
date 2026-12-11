from manim import *
import numpy as np
class corazon(Scene):
    def construct(self):
        text0=Text('</Función corazón>',font="Noto Sans Math",font_size=80,t2c={'</':'#ff7d26','>':'#ff7d26'}).shift(DOWN*0.4)
        self.play(Write(text0), run_time=0.3)
        self.wait(0.5)
        self.play(Unwrite(text0), run_time=0.2)

        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=7,
            y_length=7,
            axis_config={"include_numbers": False},
        )
        self.add(axes)

        n_steps = 120
        valores_a = np.linspace(0, 20, n_steps)
        text3 = MathTex(
            r"(sin(a \cdot \frac{\pi}{10} + x))^2+",font_size=20, color=WHITE
        ).to_edge(RIGHT, buff=2)

        text4=MathTex(r"(cos(a \cdot \frac{\pi}{10} + y))^2=1.2+0.7 |x|y",font_size=20, color=WHITE).next_to(text3, DOWN)
        for a in valores_a:
            text3_nuevo = MathTex(
                r"(sin(" + str(round(a, 2)) + r" \cdot \frac{\pi}{10} + x))^2+",font_size=20, color=WHITE
            ).to_edge(RIGHT, buff=2).shift(DOWN*2)
            text4_nuevo=MathTex(r"(cos(" + str(round(a, 2)) + r" \cdot \frac{\pi}{10} + y))^2=1.2+0.7 |x|y", font_size=20, color=WHITE).next_to(text3_nuevo, DOWN)
            self.play(ReplacementTransform(text3, text3_nuevo), ReplacementTransform(text4, text4_nuevo), run_time=0.07)
            text3=text3_nuevo
            text4=text4_nuevo
            corazon=axes.plot_implicit_curve(
                lambda x, y:(np.sin(a * PI / 10) + x) ** 2 + (np.cos(a * PI / 10) + y) ** 2 - (1.2 + 0.7 * abs(x) * y),
                color=RED
            )
            self.play(Create(corazon), run_time=0.07)
        self.wait(3)

        self.clear()
        self.add(axes)

        def make_curve(a):
            def implicit_func(x, y):
                return (
                    (np.sin(a * PI / 10) + x) ** 2
                    + (np.cos(a * PI / 10) + y) ** 2
                    - (1.2 + 0.7 * abs(x) * y)
                )
 
            return axes.plot_implicit_curve(
                implicit_func,
                color=RED,
                stroke_width=1.5,
                stroke_opacity=0.6,
            )
        curvas = VGroup(*[make_curve(a) for a in valores_a])
        self.play(*[Create(c, run_time=0.15) for c in curvas], lag_ratio=0.4, run_time=15)
        self.wait(3)
