import random
import numpy as np
import math
from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.recorder import RecorderService
#from manim_voiceover.services.gtts import GTTSService

class EDO(VoiceoverScene):
    def construct(self):
        self.set_speech_service(RecorderService(transcription_model=None, push_to_talk=False))
        #self.set_speech_service(GTTSService(lang="es"))
        
        #Intro---------------------------------------------------
        with self.voiceover(text="Una buena forma de iniciar el video es preguntándonos") as tracker:
            baby_thinking=ImageMobject("monkey.gif").scale(1.5).shift(DOWN*0.5)
            self.play(FadeIn(baby_thinking))
            self.wait(1.5)

        with self.voiceover(text="¿Qué es un vector ortogonal?") as tracker:
            Titulo_intro=Title(f"¿Qué es un vector ortogonal?")
            self.play(Write(Titulo_intro))
        self.play(Unwrite(Titulo_intro), FadeOut(baby_thinking), run_time=0.2)
        #-------------------------------------------------------

        #Explicando los ortogonales_1---------------------------
        with self.voiceover(text="Bueno, imaginemos que tenemos un plano cartesiano") as tracker:
            ax=Axes(
                axis_config={'tip_shape':StealthTip},
                x_range=[-10,10,1],
                y_range=[-10,10,1],
            )
            label=ax.get_axis_labels()
            self.play(Write(label),Create(ax), run_time=5)

        with self.voiceover(text="Y dentro tenemos un vector de coordenadas tres coma dos") as tracker:
            vector_1=Vector([3,2]).set_color(BLUE)
            label2=vector_1.coordinate_label(color=BLUE)
            vector_2=Vector([-2,3]).set_color(BLACK)
            label3=vector_2.coordinate_label(color=BLACK)
            self.play(Create(vector_1), Create(vector_2),Write(label3), Write(label2))


        with self.voiceover(text="Y podemos generar sus vectores ortogonales encontrando un conjunto de vectores tal que su producto escalar con el primer vector sea igual a cero") as tracker:
            grupo1=VGroup(ax, vector_1, label2, label,vector_2,label3)
            self.play(grupo1.animate.scale(0.7).shift(UP*0.7))
            texto1=MathTex(r"(3,2) \circ (x_0,y_0)=0").next_to(grupo1, buff=1, direction=DOWN)
            self.play(Write(texto1))
            texto2=MathTex(r"3*x_0+2*y_0=0").next_to(grupo1, buff=1, direction=DOWN)
            self.play(ReplacementTransform(texto1, texto2), run_time=2.5)
            texto3=MathTex(r"3*x_0=-2y_0").next_to(grupo1, buff=1, direction=DOWN)
            self.play(ReplacementTransform(texto2, texto3), run_time=2.5)
            texto4=MathTex(r"\frac{-2}{3}x_0=y_0").next_to(grupo1, buff=1, direction=DOWN)
            self.play(ReplacementTransform(texto3, texto4), run_time=2.5)
            self.play(Create(vector_2.set_color(RED)), Write(label3.set_color(RED)))

        with self.voiceover(text="Si nos fijamos bien podemos notar que la pendiente de la recta ortogonal es el recíproco negativo a la pendiente de la otra recta") as tracker:
            texto4_=MathTex(r"\frac{-2}{3}x_0=y_0 \perp \frac{3}{2}x=y").next_to(grupo1, buff=1, direction=DOWN)
            self.play(ReplacementTransform(texto4, texto4_), run_time=2.5)

        #-------------------------------------------------------
        self.wait(3)
        
        self.clear()

        #Circulos y sus ED--------------------------------------
        with self.voiceover(text="Y ahora, con esto bien claro, podemos empezar a explicar que son las curvas ortogonales a las tangentes de una familia de curvas, y para representar esto podemos centrarnos en una familia de circulos como esta") as tracker:
            ax2=Axes(
                axis_config={'tip_shape':StealthTip},
                x_range=[-10,10,1],
                y_range=[-10,10,1],
            )
            label4=ax2.get_axis_labels()

            num_cicles=8
            circles1=[0]*num_cicles
        
            self.add(label4,ax2)
            for i in range(num_cicles):
                circles1[i]=Circle(radius=0.3*(i+1))
                self.play(Create(circles1[i]), run_time=1.5)
                
        with self.voiceover(text="Además, si tenemos su fórmula, podemos obtener su ecuación diferencial, la cual no es nada más que la pendiente de la recta tangente a estos mismos circulos") as tracker:
            group1=VGroup(*circles1, ax2, label4)
            group2=group1.copy().scale(0.5).shift(LEFT*3.5)

            self.play(ReplacementTransform(group1, group2))
            textos=[r"x^2+y^2=c^2",r"\frac{d}{dx}(x^2+y^2)=\frac{d}{dx}(c^2)", r"2x+2y\frac{dy}{dx}=0", r"\frac{dy}{dx}=\frac{-x}{y}"]
            textosmatix=[0]*len(textos)
            
            texto5=MathTex(textos[0]).shift(RIGHT*3)
            self.play(Write(texto5))
            for i in range (1, len(textos)):
                texto6=MathTex(textos[i]).shift(RIGHT*3)
                self.play(ReplacementTransform(texto5,texto6))
                texto5=texto6
                self.wait(2)

        with self.voiceover(text="Aqui les hice una representación rápida de como sin importar el círculo podemos tomar un punto y la recta tangente a este mismo") as tracker:
            self.play(Unwrite(texto6))
            group3=group2.copy().scale(2).shift(RIGHT*3.5)
            self.play(ReplacementTransform(group2, group3))

            num_cicles=8
            circles2=[0]*num_cicles
            alpha=[0]*num_cicles
            points=[0]*num_cicles
            tangents=[0]*num_cicles
            meantime=[0]*num_cicles
            for i in range(num_cicles):
                circles2[i]=Circle(radius=0.3*(i+1))
                alpha[i]=ValueTracker(0+(random.random()))
                points[i]=always_redraw(lambda i=i: Dot(circles2[i].point_from_proportion(alpha[i].get_value()), color=GREEN))
                tangents[i]=always_redraw(lambda i=i: TangentLine(circles2[i], alpha=alpha[i].get_value(), color=YELLOW, length=6))
                meantime[i]=alpha[i].animate.set_value(1)
            self.play(Create(points[0]),Create(points[1]),Create(points[2]),Create(points[3]),Create(points[4]),Create(points[5]),Create(points[6]),Create(points[7]),)
            self.play(Create(tangents[0]),Create(tangents[1]),Create(tangents[2]),Create(tangents[3]),Create(tangents[4]),Create(tangents[5]),Create(tangents[6]),Create(tangents[7]))
            self.play(*meantime, rate_func=rush_into, run_time=3.5)
        #-------------------------------------------------------
        self.wait(3)
        self.clear()
        #-------------------------------------------------------
            
        with self.voiceover(text="Para ilustrarlo mejor, si tomamos un circulo para inspeccionarlo y elejimos 4 puntos le podemos aplicar la ecuación diferencial para tener las rectas tangentes a cada uno,y como ya vimos, podemos trazar las rectas ortogonales de cada recta tangente") as tracker:
            ax3=Axes(
                axis_config={'tip_shape':StealthTip},
                x_range=[-20,20,1],
                y_range=[-10,10,1],
            )
            label5=ax3.get_axis_labels()
            circle1=Circle(radius=0.3*(8))
            self.play(Create(ax3), Write(label5))
            self.play(Create(circle1))
            
            num_tangents=4
            points2=[0]*num_tangents
            tangents2=[0]*num_tangents
            perpendicular=[0]*num_tangents

            for i in range(num_tangents):
                points2[i]=Dot(circle1.point_at_angle(2*PI/num_tangents*i+PI/4), radius=0.1, color=GREEN)
                tangents2[i]=TangentLine(circle1, 1/num_tangents*i+1/8, length=6, color=YELLOW)
                self.play(Create(points2[i]))
                self.play(Create(tangents2[i]))

            perpendicular[0]=ax3.plot(lambda x, i=1: i*x, color=BLUE)
            perpendicular[1]=ax3.plot(lambda x, i=-1: i*x, color=BLUE)
            self.play(Create(perpendicular[0]))
            self.play(Create(perpendicular[1]))
        self.wait(2)

        self.clear()
        with self.voiceover(text="Ya con todo este conocimiento, aqui voy graficar otra familia de curvas") as tracker:
            ax4=Axes(
                axis_config={'tip_shape':StealthTip},
                x_range=[-10,10,1],
                y_range=[-5,5,1],
            ).scale(0.5).shift(LEFT*3)
            parabolas_num=4
            parabola=[]
            self.play(Create(ax4))
            for j in range(-parabolas_num,parabolas_num+1):
                p=ax4.plot(lambda x, j=j,i=2: j/(1+x**i), color=BLUE)
                parabola.append(p)
                self.play(Create(p), run_time=0.5)

        with self.voiceover(text="De la forma que ya vimos antes y sabiendo que dx/dy es la pendiente, le sacamos su grupo de curvas ortogonales aprlicando el reciproco negativo a la ecuación diferencial y podemos proceder a resolverla") as tracker:
            textos_2=[ r"y=\frac{C}{1+x^2}", r"\frac{dy}{dx}=\frac{1+x^2}{2xy}", r"y\,dy=\frac{1+x^2}{2x}dx", r"\int y\,dy = \int \frac{1+x^2}{2x}dx", r"y^2=\ln|x|+\frac{1}{2}x^2+C"]
            textosmatix_2=[0]*len(textos_2)
            
            texto5_2=MathTex(textos_2[0]).shift(RIGHT*3)
            self.play(Write(texto5_2.shift(RIGHT*0.5)))
            for i in range (1, len(textos_2)):
                texto6_2=MathTex(textos_2[i]).shift(RIGHT*3)
                self.play(ReplacementTransform(texto5_2,texto6_2))
                texto5_2=texto6_2
                self.wait(2)
        self.wait(2)
        self.clear()
        with self.voiceover(text="y hora puedo tomar un punto, evaluar las derivadas de cada familia en ese mismo y luego trazar con blanco las rectas tangentes de cadad familia y como era de esperarse son ortogonales") as tracker: 
            ax5=Axes(
                axis_config={'tip_shape':StealthTip},
                x_range=[-10,10,1],
                y_range=[-5,5,1],
            )
            self.play(Create(ax5))
            parabolas_num_2=4
            parabola_2=[]

            for j in range(-parabolas_num_2,parabolas_num_2+1):
                p_2=ax5.plot(lambda x, j=j: j/(1+x**2), color=BLUE)
                parabola_2.append(p_2)
                self.play(Create(p_2), run_time=0.5)
                
            for j in range(parabolas_num_2+1):
                p_2 = ax5.plot(
                lambda x, j=j: np.sqrt(np.maximum(np.log(x) + 0.5*x**2 + j, 0)),
                x_range=[0.1, 10],
                color=RED
                )
                parabola_2.append(p_2)
                self.play(Create(p_2), run_time=0.5)
            
            for j in range(parabolas_num_2+1):
                p_2 = ax5.plot(
                lambda x, j=j: -np.sqrt(np.maximum(np.log(x) + 0.5*x**2 + j, 0)),
                x_range=[0.1, 10],
                color=RED
                )
                parabola_2.append(p_2)
                self.play(Create(p_2), run_time=0.5)
            for j in range(parabolas_num_2+1):
                p_2 = ax5.plot(
                lambda x, j=j: np.sqrt(np.maximum(np.log(x) + 0.5*x**2 + j, 0)),
                x_range=[0.1, 10],
                color=RED
                ).flip().shift(LEFT*6.1)
                parabola_2.append(p_2)
                self.play(Create(p_2), run_time=0.5)
            for j in range(parabolas_num_2+1):
                p_2 = ax5.plot(
                lambda x, j=j: -np.sqrt(np.maximum(np.log(x) + 0.5*x**2 + j, 0)),
                x_range=[0.1, 10],
                color=RED
                ).flip().shift(LEFT*6.1)
                parabola_2.append(p_2)
                self.play(Create(p_2), run_time=0.5)
            point_2=Dot(point=ORIGIN, radius=0.05, color=GREEN).shift(UP*1.28+RIGHT*0.62)
            self.play(Create(point_2), run_time=0.5)
            raciel=ax5.plot(lambda x,i=-2: i*x).shift(RIGHT*1.27)
            self.play(Create(raciel), run_time=0.5)
            raciel2=ax5.plot(lambda x,i=1/2: i*x).shift(UP*1.02)
            self.play(Create(raciel2), run_time=0.5)
        self.wait(2)
        self.clear()
        with self.voiceover(text="Por último, recuerden que este video no lo patrocinó fismat pero igual me obligaron a poner su banner, igual gracias por su atención") as tracker: 
            gracias=ImageMobject("gracias.jpg")
            self.play(FadeIn(gracias))
            gracias2=ImageMobject("fismat.png").scale(1.5)
            self.wait(2)
            self.play(FadeOut(gracias))
            self.play(FadeIn(gracias2))
            self.wait(2)
            self.play(FadeOut(gracias2))
        #-------------------------------------------------------
