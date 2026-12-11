import random
from manim import *
numero_rectangulos=20
A=[0] * numero_rectangulos
rectangle1=[0] * numero_rectangulos
for i in range(numero_rectangulos):
    A[i]=random.randint(0, 10)

class IsertionSort(Scene):
    def construct(self):

        rectangle1[0]=Rectangle(width=0.8, height=A[0])
        for j in range(1, numero_rectangulos):
            rectangle1[j]=Rectangle(width=0.8, height=A[j])

        for k in range(1, numero_rectangulos):
            rectangle1[k].next_to(rectangle1[k-1], buff=0, direction=RIGHT)

        group1=VGroup(*rectangle1).move_to(ORIGIN).scale_to_fit_width(6).scale_to_fit_height(6)
        group1.arrange(buff=0,aligned_edge=DOWN)
        text1=Text('</Isertion sort>',font="Noto Sans Math",font_size=80,
                   t2c={'</':'#ff7d26','>':'#ff7d26'}
                   ).shift(DOWN*0.4)
        self.play(Write(text1))
        self.wait(3)
        self.play(Unwrite(text1))
        self.play(
            Create(group1)
        )

        for l in range (1, numero_rectangulos):
            rectangle1[l].set_stroke(RED).set_fill(RED, opacity=1)
            self.wait(0.25)
            rectangle1[l].set_stroke(WHITE).set_fill(opacity=0)
            k=l
            while k>=1 and A[k]<A[k-1]:
                pos1=rectangle1[k].get_bottom()
                pos2=rectangle1[k-1].get_bottom()

                rectangle1[k].set_fill(GREEN, opacity=1)
                rectangle1[k-1].set_fill(GREEN, opacity=1)

                self.play(
                    rectangle1[k].animate.shift(UP*0.4),
                    rectangle1[k-1].animate.shift(UP*0.4),
                    run_time=0.25
                )

                self.play(
                    rectangle1[k].animate.shift(DOWN*0.4),
                    rectangle1[k-1].animate.shift(DOWN*0.4),
                    rectangle1[k].animate.move_to(pos2, aligned_edge=DOWN ),
                    rectangle1[k-1].animate.move_to(pos1, aligned_edge=DOWN ),
                    run_time=0.25
                )
                rectangle1[k].set_fill(opacity=0)
                rectangle1[k-1].set_fill(opacity=0)
                

                A[k], A[k-1]=A[k-1], A[k]
                rectangle1[k], rectangle1[k-1] = rectangle1[k-1], rectangle1[k]
                k-=1

        for n in range(numero_rectangulos):
                rectangle1[n].set_fill(GREEN, opacity=1)
                self.wait(0.2)

        self.wait(5)

    
