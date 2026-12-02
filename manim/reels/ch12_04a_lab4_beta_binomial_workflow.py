import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(7.0, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class Lab4BetaBinomialWorkflow(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 12 · LAB 4",
            "Workflow Lab 4 (Beta–Binomial):\nCập nhật Tỷ lệ Hoàn thành Bài học!",
            "Prior Beta(3, 2) + Dữ liệu (18/25 hoàn thành) → Beta(21, 9)",
            hold=2.0,
        )

        mark("s1")
        c = cap("4 bước chuẩn Lab 4: Prior Beta(3, 2) → Cộng 18 Đạt & 7 Chưa đạt", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        a_tr, b_tr = ValueTracker(3.0), ValueTracker(2.0)
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 6.2, 1], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        xs = np.linspace(0.01, 0.99, 130)

        def dyn_cur():
            a, b = a_tr.get_value(), b_tr.get_value()
            pts = [ax.c2p(x, beta_pdf(x, a, b)) for x in xs]
            col = BLUE if a < 5 else GOLD
            cur = VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), color=col, fill_color=col, fill_opacity=0.28, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_txt():
            a, b = a_tr.get_value(), b_tr.get_value()
            mu = a / (a + b)
            sd = math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))
            return para(f"Beta({a:.0f}, {b:.0f})  |  Kỳ vọng E[θ] = {mu:.3f}  |  95% CI ≈ [{mu-1.96*sd:.2f}, {mu+1.96*sd:.2f}]", 19, GOLD, y=-2.85, w=7.6)

        live_c = always_redraw(dyn_cur)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), FadeIn(live_c), FadeIn(live_t), run_time=1.4)
        self.wait(1.0)
        self.play(a_tr.animate.set_value(21.0), b_tr.animate.set_value(9.0), run_time=4.0, rate_func=smooth)
        self.wait(1.6)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("α_post = α₀ + k = 3 + 18 = 21   |   β_post = β₀ + (n−k) = 2 + 7 = 9\nDùng beta.ppf([0.025, 0.975], 21, 9) để xuất khoảng tin cậy Bayes 95%!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
