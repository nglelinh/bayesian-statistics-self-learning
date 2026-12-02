import json, math, os
import numpy as np
from common import *


class Lab7RegressionBandVsPred(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 12 · LAB 7",
            "Lab 7 (Hồi quy Bayes):\nKhoảng Tin cậy Đường μ vs Khoảng Dự báo ỹ!",
            "Vì sao khoảng dự báo cho 1 cá thể luôn rộng hơn dải đường trung bình",
            hold=2.0,
        )

        mark("s1")
        c = cap("Hồi quy Bayes trong Lab 7: Phân biệt rõ 2 dải bất định!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 10, 2], y_range=[0, 16, 4], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xs = np.linspace(0.5, 9.5, 24)
        rng = np.random.default_rng(1207)
        ys = 2.0 + 1.1 * xs + rng.normal(0, 1.4, size=len(xs))
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.075, color=WHITE) for x, y in zip(xs, ys)])

        xs_g = np.linspace(0.2, 9.8, 40)
        # Inner narrow band (mean uncertainty) vs outer wide band (mean + sigma!)
        hi_mu = [ax.c2p(x, 2.0 + 1.1 * x + 0.45 + 0.08 * ((x - 5) ** 2)) for x in xs_g]
        lo_mu = [ax.c2p(x, 2.0 + 1.1 * x - 0.45 - 0.08 * ((x - 5) ** 2)) for x in xs_g]
        band_mu = Polygon(*hi_mu, *lo_mu[::-1], color=GREEN, fill_color=GREEN, fill_opacity=0.40, stroke_width=1.5)

        hi_pr = [ax.c2p(x, min(15.8, 2.0 + 1.1 * x + 2.8 + 0.08 * ((x - 5) ** 2))) for x in xs_g]
        lo_pr = [ax.c2p(x, max(0.2, 2.0 + 1.1 * x - 2.8 - 0.08 * ((x - 5) ** 2))) for x in xs_g]
        band_pr = Polygon(*hi_pr, *lo_pr[::-1], color=BLUE, fill_color=BLUE, fill_opacity=0.22, stroke_width=1.5)

        st1 = para("• Dải XANH LÁ (hẹp): Bất định của đường trung bình μ = α + β·x.\n• Dải XANH DƯƠNG (rộng): Khoảng dự báo 1 điểm mới ỹ ~ Normal(μ, σ)!", 18, WHITE, y=-2.85, w=7.6)

        self.play(Create(ax), FadeIn(dots), FadeIn(band_mu), run_time=1.8)
        self.wait(1.2)
        self.play(FadeIn(band_pr), FadeIn(st1), run_time=1.8)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Var(ỹ | x) = Var(μ | x) + E[σ²]  ⇒  Khoảng dự báo luôn rộng hơn hẳn!\nTrong PyMC: dùng pm.sample_posterior_predictive() để vẽ dải ngoài!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
