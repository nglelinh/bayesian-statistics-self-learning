import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(8.0, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class Lab6MixturePriorBimodal(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 12 · LAB 6",
            "Prior Hỗn hợp (Mixture Prior):\nTrọng số Hai Đỉnh Thay đổi theo Dữ liệu!",
            "50% đồng xu Sấp (Beta(2,8)) + 50% đồng xu Ngửa (Beta(8,2))",
            hold=2.0,
        )

        mark("s1")
        c = cap("Prior 2 đỉnh 50/50: Đồng xu hoặc thiên Sấp (0.2) hoặc thiên Ngửa (0.8)!", 20, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        w_tr = ValueTracker(0.50)  # weight on Beta(8, 2) vs Beta(2, 8)
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 4.2, 1], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        xs = np.linspace(0.01, 0.99, 140)

        def dyn_mix():
            w = w_tr.get_value()
            # Component 1: Beta(2, 8) -> updated on 1 Head: Beta(3, 8); Component 2: Beta(8, 2) -> Beta(9, 2)
            a1, b1 = (2, 8) if w < 0.55 else (3, 8)
            a2, b2 = (8, 2) if w < 0.55 else (9, 2)
            pts = [ax.c2p(x, (1 - w) * beta_pdf(x, a1, b1) + w * beta_pdf(x, a2, b2)) for x in xs]
            cur = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), color=GOLD, fill_color=GOLD, fill_opacity=0.28, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_txt():
            w = w_tr.get_value()
            if w < 0.55:
                s = "Prior hỗn hợp: w₁ = 50% (thiên Sấp)  |  w₂ = 50% (thiên Ngửa)"
            else:
                s = f"Sau 1 lần tung ra NGỬA: Trọng số đỉnh Ngửa vọt lên {w*100:.0f}% (w₂ = 80%)!"
            return para(s, 19, GOLD, y=-2.85, w=7.6)

        live_m = always_redraw(dyn_mix)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), FadeIn(live_m), FadeIn(live_t), run_time=1.4)
        self.wait(1.5)
        self.play(w_tr.animate.set_value(0.80), run_time=3.5, rate_func=smooth)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Bí quyết Lab 6: Cập nhật từng thành phần riêng như thường,\nrồi nhân trọng số ban đầu với bằng chứng biên P(D | Mₖ) để ra trọng số mới!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
