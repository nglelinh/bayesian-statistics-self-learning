import json, math, os
import numpy as np
from common import *


class PvalueSampleSizeTrap(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.1 (HIỂU LẦM P-VALUE)",
            "Bẫy Cỡ mẫu Khổng lồ:\nHiệu ứng tí hon nhưng p < 0.0001!",
            "Vì sao p-value nhỏ KHÔNG đồng nghĩa hiệu ứng lớn",
            hold=2.0,
        )

        mark("s1")
        c = cap("Thuốc mới chỉ giúp tăng 0.5% (gần như vô nghĩa về mặt thực tế)!", 23, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        n_tr = ValueTracker(50.0)
        # True tiny effect delta = 0.01 (1% lift around p0 = 0.50 -> p1 = 0.51)
        ax = Axes(x_range=[-0.12, 0.12, 0.04], y_range=[0, 42, 10], x_length=7.6, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.85, 0])
        xl = VGroup(*[Text(f"{x*100:+.0f}%", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [-0.08, -0.04, 0.0, 0.04, 0.08]])
        eff_line = DashedLine(ax.c2p(0.01, 0), ax.c2p(0.01, 40), color=GREEN, stroke_width=3)
        eff_lbl = Text("Hiệu ứng thật: +1%", font=FONT, font_size=17, color=GREEN).next_to(eff_line, UP, buff=0.06)

        def dyn_null():
            n = n_tr.get_value()
            se = math.sqrt(0.25 / n)
            xs = np.linspace(-0.115, 0.115, 160)
            pts = [ax.c2p(x, min(41.0, math.exp(-0.5 * (x / se) ** 2) / (se * math.sqrt(2 * math.pi)))) for x in xs]
            curve = VMobject(color=BLUE, stroke_width=4).set_points_smoothly(pts)
            # Tail area beyond +0.01 (red)
            xs_t = np.linspace(0.01, 0.115, 60)
            pts_t = [ax.c2p(x, min(41.0, math.exp(-0.5 * (x / se) ** 2) / (se * math.sqrt(2 * math.pi)))) for x in xs_t]
            tail = Polygon(ax.c2p(0.01, 0), *pts_t, ax.c2p(0.115, 0), color=RED, fill_color=RED, fill_opacity=0.45, stroke_width=0)
            return VGroup(tail, curve)

        def dyn_txt():
            n = n_tr.get_value()
            se = math.sqrt(0.25 / n)
            z = 0.01 / se
            pv = math.erfc(z / math.sqrt(2.0))
            col = DIM if pv >= 0.05 else (GOLD if pv >= 0.001 else RED)
            p_str = f"p = {pv:.4f}" if pv >= 0.0001 else "p < 0.0001 !!!"
            msg = "Chưa đủ cỡ mẫu để thấy sự khác biệt nhỏ này" if pv >= 0.05 else "CÓ Ý NGHĨA THỐNG KÊ — dù hiệu ứng vẫn chỉ +1%!"
            return para(f"Cỡ mẫu n = {int(round(n)):,}  |  SE = {se*100:.2f}%  |  {p_str}\n{msg}", 20, col, y=-3.2, w=7.6)

        live_c = always_redraw(dyn_null)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), Create(eff_line), FadeIn(eff_lbl), FadeIn(live_c), FadeIn(live_t), run_time=1.2)
        self.wait(1.2)
        self.play(n_tr.animate.set_value(400.0), run_time=2.8, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(2500.0), run_time=3.2, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(12000.0), run_time=3.5, rate_func=smooth)
        self.wait(1.4)

        mark("s2")
        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.2, 0])
        form = para("Khi n đủ lớn, MỌI khác biệt tí hon đều ra p < 0.0001!\nĐừng chỉ nhìn p-value — hãy nhìn CỠ HIỆU ỨNG (Effect Size) & Khoảng hậu nghiệm!", 19, GOLD, y=-5.2, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
