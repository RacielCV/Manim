from manim import *

class flor(Scene):
    def construct(self):
        ax=PolarPlane(azimuth_units="PI radians", size=6)
        flores=[]
        colores=[PINK, RED, YELLOW, WHITE]
        for i in range(1,5):
            flor=ax.plot_polar_graph(
                lambda theta: (4.2-i)*(1+np.cos(9*theta-PI*(5-i))),
                [0, TAU]
            )
            flor.set_fill(colores[i-1], opacity=1)
            flor.set_stroke(colores[i-1], opacity=1)
            flores.append(flor)
            self.play(Create(flor))
        circulo=Circle(radius=0.09,color=YELLOW, fill_opacity=1)
        self.play(Create(circulo))

        grupo1=VGroup(*flores, circulo)
        grupo2=grupo1.copy().scale(0.3).shift(DOWN*3.5+LEFT*5)
        self.play(Create(grupo2))

        grupo2=grupo1.copy().scale(0.3).shift(UP*3.5+LEFT*5)
        self.play(Create(grupo2))
        
        grupo3=grupo1.copy().scale(0.3).shift(DOWN*3.5+RIGHT*5)
        self.play(Create(grupo3))
        
        grupo4=grupo1.copy().scale(0.3).shift(UP*3.5+RIGHT*5)
        self.play(Create(grupo4))

        self.wait(5)
