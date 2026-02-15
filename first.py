from manim import *

class Parte2(Scene):
    def construct(self):

        #Fibonacci Squares---------------
        square0=Square(side_length=1, color=WHITE, fill_opacity=0)
        square2=Square(side_length=1, color=WHITE, fill_opacity=0).next_to(square0,buff=0,direction=RIGHT)
        square3=Square(side_length=2, color=WHITE, fill_opacity=0).next_to(square0,buff=0,direction=DOWN).shift(RIGHT*0.5)
        square4=Square(side_length=3, color=WHITE, fill_opacity=0).next_to(square3,buff=0,direction=LEFT).shift(UP*0.5)
        square5=Square(side_length=5, color=WHITE, fill_opacity=0).next_to(square4,buff=0,direction=UP).shift(RIGHT*1)
        square6=Square(side_length=8, color=WHITE, fill_opacity=0).next_to(square5,buff=0,direction=RIGHT).shift(DOWN*1.5)
        square7=Square(side_length=13, color=WHITE, fill_opacity=0).next_to(square6,buff=0,direction=DOWN).shift(LEFT*2.5)
        group=VGroup(square0,square2,square3,square4,square5,square6,square7).scale(0.1).shift(UP*5.88+LEFT*4.12).rotate(-PI)
        #--------------------------------

        #Fibonacci Dots in the corners---
        dot0=Dot(group[0].get_corner(DL),radius=0.02,color=WHITE)
        dot1=Dot(group[0].get_corner(UR),radius=0.02,color=WHITE)
        dot2=Dot(group[1].get_corner(DR),radius=0.02,color=WHITE)
        dot3=Dot(group[2].get_corner(DL),radius=0.02,color=WHITE)
        dot4=Dot(group[3].get_corner(UL),radius=0.02,color=WHITE)
        dot5=Dot(group[4].get_corner(UR),radius=0.02,color=WHITE)
        dot6=Dot(group[5].get_corner(DR),radius=0.02,color=WHITE)
        dot7=Dot(group[6].get_corner(DL),radius=0.02,color=WHITE)
        dot7_=Dot(group[6].get_corner(UR),radius=0.02,color=WHITE)
        group_dots_fibonacci=VGroup(dot0,dot1,dot2,dot3,dot4,dot5,dot6,dot7,dot7_,)
        #--------------------------------

        #Fibonacci arcs from one to another corner---
        arc1=ArcBetweenPoints(dot0.get_center(),dot1.get_center(),angle=-PI/2, color=WHITE)
        arc2=ArcBetweenPoints(dot1.get_center(),dot2.get_center(),angle=-PI/2, color=WHITE)
        arc3=ArcBetweenPoints(dot2.get_center(),dot3.get_center(),angle=-PI/2, color=WHITE)
        arc4=ArcBetweenPoints(dot3.get_center(),dot4.get_center(),angle=-PI/2, color=WHITE)
        arc5=ArcBetweenPoints(dot4.get_center(),dot5.get_center(),angle=-PI/2, color=WHITE)
        arc6=ArcBetweenPoints(dot5.get_center(),dot6.get_center(),angle=-PI/2, color=WHITE)
        arc7=ArcBetweenPoints(dot6.get_center(),dot7.get_center(),angle=-PI/2, color=WHITE)
        arc7_=ArcBetweenPoints(dot7.get_center(),dot7_.get_center(),angle=-PI/2, color=WHITE)
        group2=VGroup(arc2,arc3,arc4,arc5,arc6,arc7,arc7_)#The form of fibonacci itself
        #--------------------------------
        

        square=Square(side_length=6.2, color=WHITE, fill_opacity=0).shift(DOWN*0.6).set_stroke(width=0.5)#Biggest Square
        circle=Circle(radius=3.7, color=WHITE, fill_opacity=0).set_stroke(width=0.5)#Biggest Circle


        #Body of the scorpion------------ 
        circle2=Circle(radius=1, color=WHITE,fill_opacity=0).shift(LEFT*0.5+DOWN*0.5)#Belly Circle and 2nd biggest circle
        circle3=Circle(radius=0.7, color=WHITE,fill_opacity=0).shift(DOWN*1.3)#Head Circle
        circle4=Circle(radius=0.38, color=WHITE,fill_opacity=0).shift(DOWN*1.3)#Between the 3 circles in the middle of the head, the middle one
        circle5=Circle(radius=0.38, color=WHITE,fill_opacity=0).shift(DOWN*1.15+RIGHT*0.18)#Between the 3 circles in the middle of the head, the one on the right
        circle6=Circle(radius=0.38, color=WHITE,fill_opacity=0).shift(DOWN*1.45+LEFT*0.18)#Between the 3 circles in the middle of the head, the one on the left
        circle7=Circle(radius=0.38, color=WHITE,fill_opacity=0).shift(DOWN*0.95+LEFT*0.25)#The one thats on the top of the 3 circles on the middle of the head
        circle8=Circle(radius=0.1, color=WHITE,fill_opacity=0).shift(DOWN*1.1+LEFT*0.17)#The smallest circle onn the hole drawing
        dot1_=Dot(radius=0.02,color=WHITE).shift(RIGHT*0.85+DOWN*0.6)#The belly has the biggest triangle in the whole drawing, well this is the dot on the right
        dot2_=Dot(radius=0.02,color=WHITE).shift(LEFT*0.9+DOWN*1.9)#The belly has the biggest triangle in the whole drawing, well this is the dot on the left
        dot3_=Dot(radius=0.02,color=WHITE).shift(LEFT*1.46+UP*0.6)#The belly has the biggest triangle in the whole drawing, well this is the dot on the top
        line1=Line(dot1_,dot2_,color=WHITE)#The base of the triangle
        line2=Line(dot1_,dot3_,color=WHITE)#The right side of the triangle
        line3=Line(dot2_,dot3_,color=WHITE)#The left side of the triangle
        dot8=Dot(circle3.point_at_angle(-((9*PI)/32)),radius=0.02,color=WHITE)#The escorpion has like a diamond in the middle of the head, this is the dot at the bottom of the diamond
        dot9=Dot(circle5.point_at_angle(-((6*PI)/32)),radius=0.02,color=WHITE)#The escorpion has like a diamond in the middle of the head, this is the dot on the right corner
        dot10=Dot(circle6.point_at_angle(-((12*PI)/32)),radius=0.02,color=WHITE)#The escorpion has like a diamond in the middle of the head, this is the dot on the left corner
        dot11=Dot(circle4.point_at_angle(-((9*PI)/32)),radius=0.02,color=WHITE).shift(UP*0.16+LEFT*0.14)#The escorpion has like a diamond in the middle of the head, this is the dot at the top of the diamond
        dot12=Dot(circle3.point_at_angle(-((1*PI)/32)),radius=0.02,color=WHITE)#To the right of the dimond is like a little triangle, well, this is the dot of that triangle that toches the circle3
        dot13=Dot(circle3.point_at_angle(-((17*PI)/32)),radius=0.02,color=WHITE)#To the left of the dimond is like a little triangle, well, this is the dot of that triangle that toches the circle3

        dot14=Dot(circle5.point_at_angle(-((2*PI)/32)),radius=0.02,color=WHITE)#To the right of the dimond is like a little triangle, well, this is the dot that doesnt toch the circle3 or the diamond
        dot15=Dot(circle6.point_at_angle(-((16*PI)/32)),radius=0.02,color=WHITE)#To the left of the dimond is like a little triangle, well, this is the dot that doesnt toch the circle3 or the diamond

        #Just see the dots that they are linking
        line4=Line(dot1_,dot9,color=WHITE)
        line5=Line(dot2_,dot10,color=WHITE)
        line6=Line(dot9,dot8,color=WHITE)
        line7=Line(dot10,dot8,color=WHITE)
        line8=Line(dot9,dot11,color=WHITE)
        line9=Line(dot10,dot11,color=WHITE)
        line10=Line(dot11,dot3_,color=WHITE)
        line11=Line(dot12,dot9,color=WHITE)
        line12=Line(dot13,dot10,color=WHITE)
        line13=Line(dot12,dot14,color=WHITE)
        line14=Line(dot13,dot15,color=WHITE)

        group_body=VGroup(circle2,circle3,circle4,circle5,circle6,circle7,circle8,line1,line2,line3,line4,line5,line6,line7,line8,line9,line10,line11,line12,line13,line14).set_stroke(width=0.5)
        group_dots_body=VGroup(dot1_,dot2_,dot3_,dot8,dot9,dot10,dot11,dot12,dot13,dot14,dot15).set_stroke(width=0.5)
        #--------------------------------
        #--------------------------------

        #Tail of the scorpion------------
        dot16=Dot(radius=0.02, color=WHITE).shift(UP*2.52)#The tail of the scorpion only toches on 2 dot the biggest square, well, this is the one on the left
        dot17=Dot(radius=0.02, color=WHITE).shift(UP*2.1)#This dot is linked by a straight line with the dot 16
        dot18=Dot(radius=0.02, color=WHITE).shift(UP*2.52+RIGHT*0.6)#The tail of the scorpion only toches on 2 dot the biggest square, well, this is the one on the right
        dot19=Dot(radius=0.02, color=WHITE).shift(UP*1.85+RIGHT*1.2)#This point is in the beginning of the second and smaller fibonacci
        dot20=Dot(radius=0.02, color=WHITE).shift(UP*2.35)#This dot is between dot16 and dot17
        dot21=Dot(radius=0.02, color=WHITE).shift(UP*2.09+LEFT*0.38)
        dot22=Dot(group[5].get_corner(UR),radius=0.02,color=WHITE)
        dot23=Dot(group[2].get_corner(UR),radius=0.02,color=WHITE)
        dot24=Dot(group[0].get_corner(DR),radius=0.02,color=WHITE).shift(UP*0.06)
        dot25=Dot(group[1].get_corner(DL),radius=0.02,color=WHITE)
        dot26=Dot(group[6].get_corner(UR),radius=0.02,color=WHITE).shift(DOWN*0.19+LEFT*0.62)
        dot27=Dot(group[5].get_corner(UR),radius=0.02,color=WHITE).shift(LEFT*0.3)
        dot28=Dot(radius=0.02, color=WHITE).shift(UP*1.85+RIGHT*1.53)
        dot29=Dot(radius=0.02, color=WHITE).shift(UP*1.85+RIGHT*1.35)
        dot30=Dot(radius=0.02, color=WHITE).shift(UP*2.1+RIGHT*1.2)
        dot31=Dot(radius=0.02, color=WHITE).shift(UP*1.24+RIGHT*1.02)
        line15=Line(dot16,dot17,color=WHITE)
        line16=Line(dot16,dot18,color=WHITE)
        line17=Line(dot21,dot17,color=WHITE)
        line18=Line(dot22,dot7,color=WHITE)
        line19=Line(dot22,dot6,color=WHITE)
        line20=Line(dot23,dot22,color=WHITE)
        line21=Line(dot23,dot24,color=WHITE)
        line22=Line(dot19,dot28,color=WHITE)
        line23=Line(dot25,dot5,color=WHITE)
        line24=Line(dot19,dot30,color=WHITE)
        line25=Line(dot2,dot5,color=WHITE)
        arc8=ArcBetweenPoints(dot7.get_center(),dot16.get_center(),angle=-PI/2, color=WHITE)
        arc9=ArcBetweenPoints(dot7.get_center(),dot17.get_center(),angle=-PI/2, color=WHITE)
        arc10=ArcBetweenPoints(dot17.get_center(),dot18.get_center(),angle=PI/2, color=WHITE)
        arc11=ArcBetweenPoints(dot16.get_center(),dot19.get_center(),angle=-PI/4, color=WHITE)
        arc12=ArcBetweenPoints(dot18.get_center(),dot19.get_center(),angle=-PI/4, color=WHITE)
        arc13=ArcBetweenPoints(dot16.get_center(),dot19.get_center(),angle=PI/5, color=WHITE)
        arc14=ArcBetweenPoints(dot20.get_center(),dot19.get_center(),angle=PI/5, color=WHITE)
        arc15=ArcBetweenPoints(dot21.get_center(),dot16.get_center(),angle=-PI/2, color=WHITE)
        arc16=ArcBetweenPoints(dot7.get_center(),dot7_.get_center(),angle=PI/4, color=WHITE)
        arc17=ArcBetweenPoints(dot7.get_center(),dot26.get_center(),angle=PI/4, color=WHITE)
        arc18=ArcBetweenPoints(dot27.get_center(),dot26.get_center(),angle=PI/4, color=WHITE)
        arc19=ArcBetweenPoints(dot31.get_center(),dot29.get_center(),angle=PI/2, color=WHITE)
        group3=group2.copy().scale(0.4).rotate(-PI).shift(UP*0.8+RIGHT*2.4)
        grouptail=VGroup(line15,line16,line17,line18,line19,line20,line21,line22,line23,line24,line25,arc8,arc9,arc10,arc11,arc12,arc13,arc14,arc15,arc16,arc17,arc18,arc19,group2,group3).set_stroke(width=0.5)
        group_dots_tail=VGroup(dot16,dot17,dot18,dot19,dot20,dot21,dot22,dot23,dot24,dot25,dot26,dot27,dot28,dot29,dot30,dot31).set_stroke(width=0.5)
        #--------------------------------
        

        #Like thorns---------------------
        dot32=Dot(radius=0.02, color=WHITE).shift(UP*0.14+LEFT*0.5)
        dot33=Dot(radius=0.02, color=WHITE).shift(UP*0.4+LEFT*0.48)
        dot34=Dot(radius=0.02, color=WHITE).shift(UP*1.3)

        arc20=ArcBetweenPoints(dot32.get_center(),dot34.get_center(),angle=PI/4,color=WHITE)
        arc21=ArcBetweenPoints(dot33.get_center(),dot34.get_center(),angle=PI/4,color=WHITE)

        group4=VGroup(arc20,arc21).shift(DOWN*0.1+RIGHT*0.1).set_stroke(width=0.5)
        group5=group4.copy().shift(DOWN*0.48+RIGHT*0.48).set_stroke(width=0.5)
        group6=group4.copy().flip().shift(DOWN*2+LEFT*1.25).rotate(PI/2.5).set_stroke(width=0.5)
        group7=group6.copy().shift(UP*0.5+LEFT*0.25).set_stroke(width=0.5)
        group8=VGroup(group4,group5,group6,group7).set_stroke(width=0.5)
        #--------------------------------

        
        #Arms----------------------------
        dot32=dot15.copy().shift(DOWN*0.5)#shoulder triangle bottom right corner
        dot33=dot32.copy().shift(LEFT*0.38)#shoulder triangle bottom left corner
        dot34=dot15.copy().shift(LEFT*0.43+DOWN*0.03)
        dot35=dot33.copy().shift(LEFT*0.53+DOWN*0.2)
        dot36=dot15.copy().shift(DOWN*0.25)#middle of the line26
        dot37=dot8.copy().shift(DOWN*1.5)
        dot38=dot32.copy().shift(LEFT*0.19)#middle of the line27
        dot39=dot15.copy().shift(DOWN*0.25+LEFT*0.58)
        dot40=dot33.copy().shift(LEFT*0.24+DOWN*0.35)
        dot41=dot8.copy().shift(DOWN*1.8)
        dot42=dot35.copy().shift(LEFT*0.38+UP*0.2)
        line26=Line(dot15,dot32)
        line27=Line(dot32,dot33)
        line28=Line(dot15,dot33)
        line29=Line(dot34,dot35)
        line30=Line(dot36,dot34)
        line31=Line(dot36,dot35,color=WHITE)
        line32=Line(dot36,dot38,color=WHITE)
        line33=Line(dot32,dot39,color=WHITE)
        line34=Line(dot33,dot40,color=WHITE)

        arc22=ArcBetweenPoints(dot35.get_center(),dot37.get_center(),angle=PI/1.7,color=WHITE)
        arc23=ArcBetweenPoints(dot40.get_center(),dot37.get_center(),angle=PI/2,color=WHITE)
        arc24=ArcBetweenPoints(dot40.get_center(),dot41.get_center(),angle=PI/2,color=WHITE)
        arc25=ArcBetweenPoints(dot42.get_center(),dot40.get_center(),angle=-PI/2,color=WHITE)
        arc26=ArcBetweenPoints(dot42.get_center(),dot41.get_center(),angle=PI/2,color=WHITE)
        arc27=ArcBetweenPoints(dot42.get_center(),dot37.get_center(),angle=PI/2,color=WHITE)

        
        group9=VGroup(line26,line27,line28,line29,line30,line31,line32,line33,line34,arc22,arc23,arc24,arc25,arc26,arc27).set_stroke(width=0.5)
        group10=group9.copy().flip().shift(RIGHT*2.03+UP*1.46).rotate(23*PI/64).set_stroke(width=0.5)
        group11=VGroup(dot32,dot33,dot34,dot35,dot36,dot37,dot38,dot39,dot40,dot41,dot42).set_stroke(width=0.5)
        group12=group11.copy().flip().shift(RIGHT*2.03+UP*1.46).rotate(23*PI/64).set_stroke(width=0.5)
        #--------------------------------


        #--------------------------------
        text1=Text('</ARQUIMAX 27>',font="Noto Sans Math",font_size=80,
                   t2c={'</':'#ff7d26','>':'#ff7d26'}
                   ).shift(DOWN*0.4)
        #--------------------------------

        self.play(
                DrawBorderThenFill(circle),
                  DrawBorderThenFill(square),
                  run_time=2
                  )

        self.play(
                  Create(group_body),
                  run_time=4
                  )

        self.play(
                  Create(group8),#thorns
                  run_time=2
                  )

        self.play(
                  Create(group9),#arm left
                  Create(group10),#arm right
                  Create(grouptail),
                  run_time=3
                )

        #Dots I dont want to be shown in the animation
        self.play(
                  FadeIn(group_dots_fibonacci),
                  FadeIn(group_dots_body),
                  FadeIn(group_dots_tail),
                  FadeIn(group11),
                  FadeIn(group12),
                  run_time=2
                )
        self.play(Write(text1))
        self.wait(6)
