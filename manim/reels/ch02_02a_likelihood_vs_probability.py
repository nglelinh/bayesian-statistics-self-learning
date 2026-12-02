import json, math, os
import numpy as np
from common import *


class LikelihoodVsProbability(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.2 (VIDEO 1/2)",
            "Likelihood ≠ Xác suất!\nTrượt Giả thuyết θ trên Dữ liệu 7/10 Ngửa",
            "Dữ liệu cố định — Tham số θ mới là biến chạy",
            hold=2.0,
        )

        mark("s1")
        c = cap("Đã quan sát cố định: 7 Ngửa / 10 lần tung → Quét từng giả thuyết θ!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        th_tr = ValueTracker(0.20)
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 0.32, 0.05], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        xs = np.linspace(0.01, 0.99, 150)
        like_fn = lambda th: math.comb(10, 7) * (th**7) * ((1 - th)**3)
        full_curve = VMobject(color=GREEN, stroke_width=4).set_points_smoothly([ax.c2p(x, like_fn(x)) for x in xs])

        # Reference point at theta = 0.5
        l_50 = like_fn(0.5)
        d_50 = Dot(ax.c2p(0.5, l_50), radius=0.09, color=BLUE)
        l_50_line = DashedLine(ax.c2p(0.5, 0), ax.c2p(0.5, l_50), color=BLUE, stroke_width=2)

        def dyn_probe():
            th = th_tr.get_value()
            lv = like_fn(th)
            dot = Dot(ax.c2p(th, lv), radius=0.13, color=GOLD)
            vline = Line(ax.c2p(th, 0), ax.c2p(th, lv), color=GOLD, stroke_width=3)
            return VGroup(vline, dot)

        def dyn_txt():
            th = th_tr.get_value()
            lv = like_fn(th)
            lr = lv / l_50
            col = RED if lv < 0.05 else (GOLD if abs(th - 0.7) < 0.05 else BLUE)
            return para(f"Thử θ = {th:.2f}  →  L(θ | 7/10) = {lv:.4f}\nTỷ số hợp lý so với đồng xu cân (θ=0.5):  LR = {lr:.2f}×", 20, col, y=-2.95, w=7.6)

        live_p = always_redraw(dyn_probe)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), Create(full_curve), Create(l_50_line), FadeIn(d_50), FadeIn(live_p), FadeIn(live_t), run_time=1.5)
        self.wait(0.8)
        self.play(th_tr.animate.set_value(0.50), run_time=2.4, rate_func=smooth)
        self.wait(1.0)
        self.play(th_tr.animate.set_value(0.70), run_time=2.4, rate_func=smooth)
        self.wait(1.4)
        self.play(th_tr.animate.set_value(0.90), run_time=2.4, rate_func=smooth)
        self.wait(1.0)
        self.play(th_tr.animate.set_value(0.70), run_time=1.8, rate_func=smooth)

        # Area check: integral of C(10,7) * theta^7 * (1-theta)^3 over [0,1] = 1/11 = 0.0909 != 1!
        mark("s2")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.05, 0])
        form = para("Diện tích dưới đường Likelihood ∫ L(θ)dθ = 1/11 ≈ 0.091 ≠ 1!\nLikelihood KHÔNG phải xác suất của θ — nó chỉ đo độ ủng hộ tương đối (LR = 2.28×)!", 19, GOLD, y=-5.05, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
