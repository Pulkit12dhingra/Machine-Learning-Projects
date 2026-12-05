from manim import *
import numpy as np

class RealEstateOLS(Scene):
    def construct(self):
        # Title
        title = Text("House Price Trend Over Time", font_size=36)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.to_edge(UP))

        # Axes: X = Year, Y = Price
        axes = Axes(
            x_range=[0, 10, 1],  # 10 years
            y_range=[0, 1000, 200],
            x_length=10,
            y_length=6,
            axis_config={"color": GREY},
            tips=False
        )
        x_label = axes.get_x_axis_label("Years since 2013")
        y_label = axes.get_y_axis_label(r"Price (in \$1000s)")  # Escaped dollar sign
        labels = VGroup(x_label, y_label)
        self.play(FadeOut(title))
        self.play(Create(axes), Write(labels))
        self.wait(0.5)

        # Generate synthetic house price data
        np.random.seed(1)
        years = np.linspace(0, 10, 12)
        prices = 50 * years + 200 + np.random.normal(0, 50, size=years.shape)

        # Plot data points
        points = VGroup()
        for x, y in zip(years, prices):
            dot = Dot(axes.coords_to_point(x, y), color=BLUE, radius=0.06)
            points.add(dot)

        self.play(LaggedStartMap(FadeIn, points, shift=DOWN, lag_ratio=0.1), run_time=2)
        self.wait(0.5)
        
        # Narration text overlay
        note = Text(
            "We observe an upward trend...\nLet's draw a line that fits best.",
            font_size=24
        ).next_to(axes, DOWN)
        self.play(Write(note))
        self.wait(1.5)
        
        # Best fit line (visually derived)
        m, b = 50, 200
        line = axes.plot(lambda x: m * x + b, x_range=[0, 10], color=YELLOW, stroke_width=4)

        self.play(Create(line))
        self.wait(2)
        self.play(FadeOut(note))
        #self.play(FadeOut(note), FadeOut(title))
        self.wait(1)
