
from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.recorder import RecorderService
#from manim_voiceover.services.gtts import GTTSService

class parte1(MovingCameraScene):
    def construct(self):
        self.set_speech_service(RecorderService(transcription_model=None, push_to_talk=False))

        with self.voiceover(text="") as tracker:
            text0=Text('</Método de bisección>',font="Noto Sans Math",font_size=80,t2c={'</':'#ff7d26','>':'#ff7d26'}).shift(DOWN*0.4)
            self.play(Write(text0))
            self.wait(1)
            self.play(Unwrite(text0))

        ax=Axes(
                x_range=[-10, 10, 1],
                y_range=[-10, 10, 1],
                )
        self.play(Create(ax))
        self.wait(1)
        parabola=ax.plot(lambda x: x**2-6, x_range=[-10, 10], use_smoothing=False, color=ORANGE)
        self.play(Create(parabola), run_time=3)
        #Hasta acá ya dibuje el plano y la parabola

        x_max=8
        x_min=-8

        text1=Tex('valor máximo del intervalo=' + str(x_max),font_size=30, color=BLUE).shift(UP*3+LEFT*4.5)
        self.play(Write(text1), run_time=2)
        punto1_0=Dot(ax.coords_to_point(x_max, 0), color=BLUE, radius=4)
        self.play(Create(punto1_0), run_time=0.5)
        punto1=Dot(ax.coords_to_point(x_max, 0), color=BLUE)
        self.play(ReplacementTransform(punto1_0, punto1))

        text2=Tex('valor mínimo del intervalo=' + str(x_min),font_size=30, color=RED).next_to(text1, buff=0.5, direction=DOWN)
        self.play(Write(text2), run_time=2)
        punto2_0=Dot(ax.coords_to_point(x_min, 0), color=RED, radius=4)
        self.play(Create(punto2_0), run_time=0.5)
        punto2=Dot(ax.coords_to_point(x_min, 0), color=RED)
        self.play(ReplacementTransform(punto2_0, punto2))
        self.wait(2)

        self.play(Unwrite(text1),Unwrite(text2))

        num_intervalos=x_max-x_min
        puntos={}
        dx=(x_max-x_min)/num_intervalos
        for i in range(int(-num_intervalos/2), int(num_intervalos/2)+1):
            puntos[i]=Dot(ax.coords_to_point(i*dx, 0), color=PURPLE)
            self.play(Create(puntos[i]), run_time=0.1)
        self.wait(2)
        puntos2={}
        lineas={}
        for i in range(int(-num_intervalos/2), int(num_intervalos/2)+1):
            puntos2[i]=Dot(ax.coords_to_point(i*dx, (i*dx)**2-6))
            self.play(Create(puntos2[i]), run_time=0.1)
            lineas[i]=DashedLine(puntos[i], puntos2[i])
            self.play(Create(lineas[i]), run_time=0.1)
        self.wait(1)

        self.camera.frame.save_state()
        rejilla=NumberPlane().set_color(RED)
        #self.add(rejilla)
        self.play(
            self.camera.frame.animate.scale(0.50).move_to(np.array([-2,2,0]))
        )

        
        text3 = MathTex(r"f(-4 \cdot dx) > 0", font_size=20, color=WHITE).next_to(puntos2[-4], buff=0.2, direction=RIGHT)
        self.play(Write(text3), run_time=3)
        text4 = MathTex(r"f(-3 \cdot dx) > 0", font_size=20, color=WHITE).next_to(puntos2[-3], buff=0.1, direction=RIGHT)
        self.play(Write(text4), run_time=3)
        text5 = MathTex(r"f(-4 \cdot dx) \cdot f(-3 \cdot dx) > 0!!!", font_size=13, color=RED).next_to(puntos2[-3], buff=0.1, direction=RIGHT).shift(UP*1+LEFT*0.3)
        self.play(Write(text5), run_time=3)

        self.play(
            self.camera.frame.animate.scale(1).move_to(np.array([1,-1,0]))
        )
        self.play(Unwrite(text5),Unwrite(text4),Unwrite(text3), run_time=0.5)
        
        text6 = MathTex(r"f(dx) < 0", font_size=20, color=WHITE).next_to(puntos2[1], buff=0.2, direction=RIGHT)
        self.play(Write(text6), run_time=3)
        text7 = MathTex(r"f(2 \cdot dx) < 0", font_size=20, color=WHITE).next_to(puntos2[2], buff=0.1, direction=RIGHT)
        self.play(Write(text7), run_time=3)
        text8 = MathTex(r"f(dx) \cdot f(2 \cdot dx) > 0!!!", font_size=13, color=RED).next_to(puntos2[2], buff=0.1, direction=RIGHT).shift(DOWN*0.5+RIGHT*0.1)
        self.play(Write(text8), run_time=3)

        self.play(Unwrite(text6),Unwrite(text7),Unwrite(text8), run_time=0.5)
        self.play(
            self.camera.frame.animate.scale(2).move_to(np.array([0,0,0]))
        )
        self.play(
            self.camera.frame.animate.scale(0.25).move_to(np.array([-1.5,0,0]))
        )

        text9 = MathTex(r"f(3 \cdot dx) > 0", font_size=20, color=WHITE).next_to(puntos2[-3], buff=0.2, direction=RIGHT)
        self.play(Write(text9), run_time=3)
        text10 = MathTex(r"f(2 \cdot dx) < 0", font_size=20, color=WHITE).next_to(puntos2[-2], buff=0.2, direction=LEFT)
        self.play(Write(text10), run_time=3)
        text11 = MathTex(r"f(3 \cdot dx) \cdot f(2 \cdot dx) < 0", font_size=15, color=GREEN).next_to(puntos2[-3], buff=0.1, direction=RIGHT).shift(RIGHT*0.09+DOWN*0.5)
        self.play(Write(text11), run_time=3)
        self.wait(1.5)
        self.play(Unwrite(text9),Unwrite(text10),Unwrite(text11), run_time=0.5)

        self.play(
            self.camera.frame.animate.scale(0.35)
        )
        text12 = Paragraph("Decimos que la raíz está cerca de cualquier", "punto morado de este invervalo", font_size=24, color=GREEN, alignment="center")
        text12.scale(0.18)  
        text12.shift(LEFT*1.5)
        self.play(Write(text12), parabola.animate.set_stroke(width=0.5))
        self.wait(2)
        self.clear()
        self.wait(9)















