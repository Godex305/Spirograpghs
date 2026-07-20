from manim import *
import numpy as np

config.background_color = BLACK
config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1920

class Multiple_Inverted_Loops(Scene):
    def construct(self):
        Title = Tex(r"$\mathbb{H}$ypotrochoid").scale(1.5).set_color_by_gradient("#5B2CFF","#8A2BE2","#2F80ED","#00D4FF").to_edge(UP)
        self.add(Title)


        
        eq1_x = Tex(r"$x(t) = (R-r)\cos t+ d\cos\left(\dfrac{R-r}{r}t\right)$").scale(0.8).next_to(Title,DOWN).set_color_by_gradient("#5B2CFF","#8A2BE2","#2F80ED","#00D4FF").shift(DOWN*0.5)
        eq1_y = Tex(r"$y(t) = (R-r)\sin t- d\sin\left(\dfrac{R-r}{r}t\right)$").scale(0.8).next_to(eq1_x,DOWN).set_color_by_gradient("#5B2CFF","#8A2BE2","#2F80ED","#00D4FF")

        value_table = Table([
            [MathTex(r"R"),MathTex(r"r"),MathTex(r"d")]
            ,
            [Text("-1.9"),Text("2"),Text("-1.2")]
            ],include_outer_lines=True,element_to_mobject= lambda x: x).to_edge(DOWN).scale(0.6).set_color_by_gradient("#00D4FF","#5B2CFF").shift(UP*0.4)
        eqn_grp = VGroup(eq1_x,eq1_y,value_table)
        self.add(eqn_grp)

        #--------------------[ CARTESIAN PLANE]---------------------------------
        #axes = NumberPlane()
        #self.add(axes)
#----------------[VARIABLE VALUES AND OUTER CIRCLE WITH CENTER]-----------------
        origin_dot  = Dot(ORIGIN).set_color(RED)
        R = -1.9
        r = 2
        d = -1.2
        Outer_Circle = Circle(radius=R,color="#89CFF0",stroke_width=2)
        self.add(Outer_Circle,origin_dot)


#--------------------[ORBIT PATH WITH THE MOVING DOT ON THE BOUNDARY]-------------
        orbit = Circle(radius=2,color="#89CFF0",stroke_width=1.2)
        angle = ValueTracker(0)
        Inner_Circle_Center = always_redraw(lambda : Dot(orbit.point_at_angle(angle.get_value()),color=RED).scale(0.5))
        self.add(orbit)
        self.add(Inner_Circle_Center)




#----------------[INNER CIRCLE WITH CENTER]-----------------------------
        Inner_Circle = always_redraw(lambda :Circle(radius=r,color="#89CFF0",stroke_width=2).scale(0.5))
        Inner_Circle.add_updater(lambda m : m.move_to(Inner_Circle_Center))
        self.add(Inner_Circle)

#-----------------[ORBIT CIRCLE RADIUS]-----------------------------------
        Orbit_circle_Radius = always_redraw(lambda :Line(origin_dot,Inner_Circle_Center,color="#89CFF0",stroke_width=2))
        self.add(Orbit_circle_Radius)


#----------------[POINT ON THE INNER CIRCLE]-----------------------------
        scale_factor=0.3
        def get_phi():
            # Rolling angle for a hypotrochoid
            return -((R-r)/r) * angle.get_value()

        point_of_spirograph = always_redraw(
            lambda: Dot(
                Inner_Circle.get_center() + d*np.array([
                    np.cos(get_phi()),
                    np.sin(get_phi()),
                    0
                ]),
                color=RED,
                radius=0.08
            )
        )

        self.add(point_of_spirograph)
#-------------------[Inner Circle Radius]--------------------------------
        Inner_Circle_radius = always_redraw(lambda :Line(Inner_Circle_Center,point_of_spirograph,color="#89CFF0",stroke_width=2))
        self.add(Inner_Circle_radius)


        #---------------------[TRACING OF THE PATH BY THE POINT OF SPIROGRAPH]-------
        trace = TracedPath(point_of_spirograph.get_center,stroke_color=YELLOW,stroke_width=2.5
).set_stroke(
    color=[RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE],
    width=3
)
        trace.add_updater(
    lambda m: m.set_color(
        interpolate_color(RED, PURPLE,angle.get_value())
    )
)
        trace.set_z_index(1)
        point_of_spirograph.set_z_index(2)
        self.add(trace)


#----------------------[Group of all Mobjects]------------------------------
        static_group = VGroup(
            Outer_Circle,
            orbit,
            origin_dot
        )

        dynamic_group = VGroup(
            Inner_Circle_Center,
            Inner_Circle,
            Orbit_circle_Radius,
            point_of_spirograph,
            Inner_Circle_radius,
        )
        Both_Group = VGroup(static_group,dynamic_group)
        Both_Group.scale(1).shift(DOWN*0.5)
#------------------[ANIMATION OF THE POINT AT THE INNER CIRCLE]-----------------
#-----------------[ANIMATION OF THE ROTATION OF INNER CIRCLE]---------------
#-----------------[Tracing of the path followed by the point of Spirograph]------
        self.play(angle.animate.set_value(22*TAU),run_time=17,rate_func=linear)
#---------------------[DECORATION ANIMATION]-------------------------------
        self.play(FadeOut(static_group),FadeOut(dynamic_group))
        self.remove(Outer_Circle,Inner_Circle,origin_dot)
        self.play(Rotate(trace,angle=2*PI,about_point=ORIGIN+(0,-0.5,0)),run_time=4,rate_func=smooth)
        self.wait(0.3)
        self.play(FadeOut(*self.mobjects))