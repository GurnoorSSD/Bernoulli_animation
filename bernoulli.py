from manim import *
from gtts import gTTS
import os

# ---------- AI Voice ----------
voice_text = """
Bernoulli's principle explains how the speed of a fluid affects its pressure.
Faster moving air creates lower pressure.
This is why airplanes can lift off the ground.
The principle is expressed as P plus 0.5 times rho times v squared equals constant.
Bernoulli's principle is essential in aviation and fluid dynamics.
"""

audio_file = "bernoulli_voice.mp3"
if not os.path.exists(audio_file):
    tts = gTTS(text=voice_text, lang='en')
    tts.save(audio_file)

# ---------- Manim Scene ----------
class BernoulliComplex(Scene):
    def construct(self):
        self.camera.background_color = "#f0f4f8"

        # ---------- Add AI voice ----------
        self.add_sound(audio_file)

        # ---------- Title ----------
        title = Text("Bernoulli's Principle", font_size=42, color="#1f77b4")
        self.play(FadeIn(title, shift=UP), run_time=2)
        self.wait(1)
        self.play(FadeOut(title, shift=UP), run_time=1)

        # ---------- Airfoil / Wing ----------
        wing = Polygon(
            [-2, 0, 0],
            [2, 0, 0],
            [1.5, 0.5, 0],
            [-1.5, 0.5, 0],
            color=BLUE, fill_opacity=0.6
        ).shift(DOWN*0.5)
        self.play(FadeIn(wing), run_time=2)

        # ---------- Airflow Arrows ----------
        arrows = VGroup()
        for i in range(-3, 4):
            arrow = Arrow(start=[i, 2, 0], end=[i, 0.7, 0], buff=0, color=GREEN)
            arrows.add(arrow)
        self.play(*[GrowArrow(a) for a in arrows], run_time=3)

        # ---------- Lift Explanation ----------
        text1 = Text("Faster air above the wing = lower pressure", font_size=28, color="#1f77b4").to_edge(UP)
        self.play(Write(text1), run_time=2)
        self.wait(2)
        self.play(FadeOut(text1))

        # ---------- Bernoulli Formula ----------
        formula = Text("P + 0.5 * ρ * v² = constant", font_size=28, color=YELLOW).to_edge(UL)
        label = Text("Pressure + dynamic pressure = constant", font_size=22, color=YELLOW).next_to(formula, DOWN, buff=0.1)
        self.play(FadeIn(formula), FadeIn(label), run_time=2)
        self.wait(2)
        self.play(FadeOut(formula), FadeOut(label))

        # ---------- Wing Lift Simulation ----------
        lift = wing.animate.shift(UP*1.0)
        self.play(lift, run_time=3)

        # ---------- Ending ----------
        final = Text("Bernoulli's Principle: Lift and Fluid Dynamics", font_size=32, color="#1f77b4")
        self.play(FadeIn(final), run_time=2)
        self.wait(3)

# ---------- Render Scene ----------
if __name__ == "__main__":
    os.system("manim -pqh bernoulli.py BernoulliComplex")
    print("✅ DONE! Check the media/videos folder for your video.")
