import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(9.5, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class TwoPriorsConverge(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.2 (PHẢN BIỆN CHỦ QUAN)",
            "Lạc quan vs Bi quan:\nDữ liệu kéo Hai Niềm tin về Cùng 1 Đích!",
            "Vì sao Prior 'chủ quan' không làm hỏng tính khách quan khoa học",
            hold=2.0,
        )

        mark("s1")
        c = cap("Hai chuyên gia tranh cãi gay gắt về tỷ lệ thật θ = 0.65!", 24, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        n_tr = ValueTracker(0.0)
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 9.5, 2], x_length=7.4, y_length=5.2,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        true_l = DashedLine(ax.c2p(0.65, 0), ax.c2p(0.65, 9.2), color=GOLD, stroke_width=2.8)
        true_t = Text("θ thật = 0.65", font=FONT, font_size=17, color=GOLD).next_to(true_l, UP, buff=0.06)
        xs = np.linspace(0.01, 0.99, 140)

        def dyn_curves():
            n = n_tr.get_value()
            h = 0.65 * n
            t = 0.35 * n
            # Optimist starts Beta(9, 2), Skeptic starts Beta(2, 9)
            pts_a = [ax.c2p(x, beta_pdf(x, 9 + h, 2 + t)) for x in xs]
            pts_b = [ax.c2p(x, beta_pdf(x, 2 + h, 9 + t)) for x in xs]
            ca = VMobject(color=GREEN, stroke_width=4.5).set_points_smoothly(pts_a)
            cb = VMobject(color=RED, stroke_width=4.5).set_points_smoothly(pts_b)
            fa = Polygon(ax.c2p(xs[0], 0), *pts_a, ax.c2p(xs[-1], 0), color=GREEN, fill_color=GREEN, fill_opacity=0.22, stroke_width=0)
            fb = Polygon(ax.c2p(xs[0], 0), *pts_b, ax.c2p(xs[-1], 0), color=RED, fill_color=RED, fill_opacity=0.22, stroke_width=0)
            return VGroup(fa, fb, ca, cb)

        def dyn_info():
            n = n_tr.get_value()
            h, t = 0.65 * n, 0.35 * n
            ma = (9 + h) / (11 + n)
            mb = (2 + h) / (11 + n)
            return para(f"Số dữ liệu quan sát: n = {int(round(n))}  (tỷ lệ thật 65%)\nXanh (Lạc quan): E[θ] = {ma:.2f}   |   Đỏ (Bi quan): E[θ] = {mb:.2f}", 20, WHITE, y=-3.05, w=7.6)

        live_c = always_redraw(dyn_curves)
        live_i = always_redraw(dyn_info)

        self.play(Create(ax), FadeIn(xl), Create(true_l), FadeIn(true_t), FadeIn(live_c), FadeIn(live_i), run_time=1.3)
        self.wait(1.4)

        mark("s2")
        self.play(n_tr.animate.set_value(15.0), run_time=3.0, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(60.0), run_time=3.5, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(160.0), run_time=3.5, rate_func=smooth)
        self.wait(1.2)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.1, 0])
        form = para("Bắt đầu trái ngược hoàn toàn (0.82 vs 0.18), nhưng sau n = 160 dữ liệu,\ncả hai đường cong HỘI TỤ KHÍT quanh 0.65 — Dữ liệu luôn lên tiếng mạnh nhất!", 19, GOLD, y=-5.1, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
