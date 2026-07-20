from manim import *
import numpy as np

config.background_color = BLACK
config.frame_width = 16
config.frame_height = 9
config.pixel_width = 1920
config.pixel_height = 1080


class StaticSpirograph(Scene):
    def construct(self):

#--------------------[ CARTESIAN PLANE]---------------------------------
        #axes = NumberPlane()
        #self.add(axes)
#----------------[VARIABLE VALUES AND OUTER CIRCLE WITH CENTER]-----------------
        origin_dot  = Dot(ORIGIN).set_color(RED)
        R = 4
        r = 1
        d = 1
        Outer_Circle = Circle(radius=R,color="#89CFF0",stroke_width=1.2)
        self.add(Outer_Circle,origin_dot)


#--------------------[ORBIT PATH WITH THE MOVING DOT ON THE BOUNDARY]-------------
        orbit = Circle(radius=2,color="#89CFF0",stroke_width=1.2)
        angle = ValueTracker(0)
        Inner_Circle_Center = always_redraw(lambda : Dot(orbit.point_at_angle(angle.get_value()),color=RED).scale(0.5))
        self.add(orbit,Inner_Circle_Center)




#----------------[INNER CIRCLE WITH CENTER]-----------------------------
        Inner_Circle = always_redraw(lambda :Circle(radius=r,color="#89CFF0",stroke_width=1.2).scale(0.5))
        Inner_Circle.add_updater(lambda m : m.move_to(Inner_Circle_Center))
        self.add(Inner_Circle)

#-----------------[ORBIT CIRCLE RADIUS]-----------------------------------
        Orbit_circle_Radius = always_redraw(lambda :Line(origin_dot,Inner_Circle_Center,color="#89CFF0",stroke_width=2))
        self.add(Orbit_circle_Radius)


#----------------[POINT ON THE INNER CIRCLE]-----------------------------
        scale_factor=0.5
        def get_phi():
            # Rolling angle for a hypotrochoid
            return -((R-r)/r) * angle.get_value()

        point_of_spirograph = always_redraw(
            lambda: Dot(
                Inner_Circle.get_center() + d*scale_factor*np.array([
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
        Inner_Circle_radius = always_redraw(lambda :Line(Inner_Circle_Center,point_of_spirograph,color="#89CFF0",stroke_width=1))
        self.add(Inner_Circle_radius)


        #---------------------[TRACING OF THE PATH BY THE POINT OF SPIROGRAPH]-------
        trace = TracedPath(point_of_spirograph.get_center,stroke_color=YELLOW,stroke_width=4
).scale(0.5)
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

        static_group.scale(0.48)
#------------------[ANIMATION OF THE POINT AT THE INNER CIRCLE]-----------------
#-----------------[ANIMATION OF THE ROTATION OF INNER CIRCLE]---------------
#-----------------[Tracing of the path followed by the point of Spirograph]------
        self.play(angle.animate.set_value(1*TAU),run_time=6,rate_func=linear)
#---------------------[DECORATION ANIMATION]-------------------------------
        self.play(FadeOut(static_group),FadeOut(dynamic_group))
        self.remove(Outer_Circle,Inner_Circle)

        self.play(Rotate(trace,angle=2*PI,about_point=ORIGIN),run_time=2,rate_func=linear)