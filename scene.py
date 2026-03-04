from manim import *

class UnitCircleIntro(Scene):
    def construct(self):
        circle = Circle(radius=2)
        axes = Axes(x_range=[-3,3], y_range=[-3,3])
        dot = Dot([2,0,0])

        self.play(Create(axes))
        self.play(Create(circle))
        self.play(FadeIn(dot))
        self.wait()
