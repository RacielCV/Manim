import random
from manim import *
numero_rectangulos=10
A=[0] * numero_rectangulos
rectangle1=[0] * numero_rectangulos
for i in range(numero_rectangulos):
    A[i]=random.randint(0, 10)

class Bouble_sort(Scene):
    def construct(self):

        rectangle1[0]=Rectangle(width=1.0, height=A[0])
        for j in range(1, numero_rectangulos):
            rectangle1[j]=Rectangle(width=1.0, height=A[j])

        for k in range(1, numero_rectangulos):
            rectangle1[k].next_to(rectangle1[k-1], buff=0, direction=RIGHT)

        group1=VGroup(*rectangle1).move_to(ORIGIN).scale_to_fit_height(6)
        group1.arrange(buff=0,aligned_edge=DOWN)
        text1=Text('</Bouble sort>',font="Noto Sans Math",font_size=80,
                   t2c={'</':'#ff7d26','>':'#ff7d26'}
                   ).shift(DOWN*0.4)
        self.play(Write(text1))
        self.wait(3)
        self.play(Unwrite(text1))
        self.play(
            Create(group1)
        )
        self.wait(3)
        for l in range (numero_rectangulos-1):
            for m in range (numero_rectangulos-l-1):
                if A[m+1]>=A[m]:
                    rectangle1[m].set_fill(RED, opacity=1)
                    self.wait(0.2)

                if A[m+1]<A[m]:
                    pos1=rectangle1[m].get_bottom()
                    pos2=rectangle1[m+1].get_bottom()

                    rectangle1[m].set_fill(GREEN, opacity=1)
                    rectangle1[m+1].set_fill(GREEN, opacity=1)

                    self.play(
                        rectangle1[m].animate.shift(UP*0.4),
                        rectangle1[m+1].animate.shift(UP*0.4),
                        run_time=0.4
                    )

                    self.play(
                        rectangle1[m].animate.shift(DOWN*0.4),
                        rectangle1[m+1].animate.shift(DOWN*0.4),
                        rectangle1[m].animate.move_to(pos2, aligned_edge=DOWN ),
                        rectangle1[m+1].animate.move_to(pos1, aligned_edge=DOWN ),
                        run_time=0.4
                    )

                    rectangle1[m].set_fill(opacity=0)
                    rectangle1[m+1].set_fill(opacity=0)

                    A[m], A[m+1] = A[m+1], A[m]
                    rectangle1[m], rectangle1[m+1] = rectangle1[m+1], rectangle1[m]
                rectangle1[m].set_fill(BLACK, opacity=0)

        for n in range(numero_rectangulos):
                rectangle1[n].set_fill(GREEN, opacity=1).set_stroke(GREEN)
                self.wait(0.2)

        self.wait(5)

    
