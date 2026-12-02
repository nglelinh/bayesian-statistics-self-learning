import json, math, os
import numpy as np
from common import *


class PpcBayesianPvalue(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 08 · BÀI 8.1",
            "Kiểm tra Dự báo Hậu nghiệm (PPC):\nTrung bình Khớp Đẹp — Đuôi Lệch Hoàn toàn!",
            "Chẩn đoán quá phân tán & Đọc Bayesian p-value đúng ngữ cảnh",
            hold=2.0,
        )

        mark("s1")
        c = cap("Thử nghiệm PPC: Rút 500 bộ dữ liệu giả y_rep từ hậu nghiệm!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # Histogram of simulated T(y_rep) = Variance of Poisson vs Observed Variance = 9.8!
        ax = Axes(x_range=[1, 11, 2], y_range=[0, 0.55, 0.1], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(str(x), font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [1, 3, 5, 7, 9, 11]])

        # Simulated Poisson variances cluster tightly around mean = 3.2!
        rng = np.random.default_rng(801)
        sim_vars = rng.normal(3.2, 0.75, size=500)
        edges = np.linspace(1.0, 7.0, 13)
        hist, _ = np.histogram(sim_vars, bins=edges, density=True)
        mids = 0.5 * (edges[:-1] + edges[1:])
        bars = VGroup()
        for m, h_v in zip(mids, hist):
            bh = max(0.03, h_v * (4.8 / 0.55))
            bars.add(Rectangle(width=0.33, height=bh, color=BLUE, fill_color=BLUE, fill_opacity=0.75).move_to(ax.c2p(m, 0) + UP * (bh / 2)))

        obs_line = DashedLine(ax.c2p(9.8, 0), ax.c2p(9.8, 0.52), color=RED, stroke_width=4)
        obs_lbl = Text("Dữ liệu thật: Var(y) = 9.8!", font=FONT, font_size=18, color=RED).next_to(obs_line, UP, buff=0.1).shift(LEFT * 0.9)

        st = para("Mô hình Poisson dự báo Var(y_rep) chỉ quanh 3.2 (cột xanh).\nNhưng dữ liệu thật có Var(y) = 9.8 nằm tuốt ngoài rìa → Bayesian p-value ≈ 0.000!", 19, RED, y=-2.85, w=7.6)

        self.play(Create(ax), FadeIn(xl), LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in bars], lag_ratio=0.06), run_time=2.0)
        self.play(Create(obs_line), FadeIn(obs_lbl), FadeIn(st), run_time=1.6)
        self.wait(2.0)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Bayesian p-value = P(T(y_rep) ≥ T(y_obs) | y):\nLý tưởng nằm quanh 0.5 (trong [0.1, 0.9]); nếu gần 0 hoặc 1 → Mô hình bỏ sót cơ chế!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
