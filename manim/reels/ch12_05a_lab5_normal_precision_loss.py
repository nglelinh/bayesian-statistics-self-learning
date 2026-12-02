import json, math, os
import numpy as np
from common import *


class Lab5NormalPrecisionLoss(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 12 · LAB 5",
            "Liên hợp Normal–Normal:\nĐộ Chính xác (τ = 1/σ²) Cộng lại Ra sao?",
            "Ước lượng điểm trung bình thi & Khoảng tin cậy Bayes",
            hold=2.0,
        )

        mark("s1")
        c = cap("Prior N(70, 10²) + 25 bài thi (TB = 78, σ = 12) → Posterior hội tụ!", 20, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        n_tr = ValueTracker(0.0)
        ax = Axes(x_range=[50, 95, 10], y_range=[0, 0.22, 0.05], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(str(x), font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [50, 60, 70, 80, 90]])
        xs = np.linspace(51, 94, 140)

        def dyn_nn():
            n = n_tr.get_value()
            tau0 = 1.0 / 100.0
            tau_d = n / 144.0
            tau_p = tau0 + tau_d
            mu_p = (tau0 * 70.0 + tau_d * 78.0) / tau_p
            sd_p = 1.0 / math.sqrt(tau_p)
            pts = [ax.c2p(x, min(0.21, math.exp(-0.5 * ((x - mu_p) / sd_p) ** 2) / (sd_p * math.sqrt(2 * math.pi)))) for x in xs]
            col = BLUE if n < 1 else GOLD
            cur = VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), color=col, fill_color=col, fill_opacity=0.28, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_ro():
            n = n_tr.get_value()
            tau0, tau_d = 1.0 / 100.0, n / 144.0
            mu_p = (tau0 * 70.0 + tau_d * 78.0) / (tau0 + tau_d)
            sd_p = 1.0 / math.sqrt(tau0 + tau_d)
            return para(f"n = {int(round(n))} bài thi  |  Posterior ~ N({mu_p:.2f}, {sd_p:.2f}²)\n95% Credible Interval: [{mu_p - 1.96*sd_p:.2f}, {mu_p + 1.96*sd_p:.2f}]", 19, GOLD, y=-2.85, w=7.6)

        live_c = always_redraw(dyn_nn)
        live_r = always_redraw(dyn_ro)

        self.play(Create(ax), FadeIn(xl), FadeIn(live_c), FadeIn(live_r), run_time=1.4)
        self.play(n_tr.animate.set_value(25.0), run_time=4.5, rate_func=smooth)
        self.wait(1.6)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Công thức 3 bước Lab 5:\n1. τ_post = 1/σ₀² + n/σ²   →   2. μ_post = trung bình có trọng số τ   →   3. σ_post = 1/√τ_post", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
