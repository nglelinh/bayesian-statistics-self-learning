import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(6.5, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class MeanMedianModeSkew(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.4 (VIDEO 1/2)",
            "Mean (MMSE), Median & Mode (MAP):\nKhi nào Tách nhau — Khi nào Chập làm Một?",
            "Ảnh hưởng của độ lệch hậu nghiệm lên 3 ước lượng điểm",
            hold=2.0,
        )

        mark("s1")
        c = cap("Kéo hậu nghiệm từ Lệch phải → Đối xứng → Lệch trái!", 25, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        a_tr = ValueTracker(2.0)
        b_tr = ValueTracker(10.0)
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 6.2, 1], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        xs = np.linspace(0.01, 0.99, 140)

        def dyn_all():
            a, b = a_tr.get_value(), b_tr.get_value()
            pts = [ax.c2p(x, beta_pdf(x, a, b)) for x in xs]
            cur = VMobject(color=BLUE, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), color=BLUE, fill_color=BLUE, fill_opacity=0.24, stroke_width=0)
            mean_v = a / (a + b)
            mode_v = (a - 1.0) / (a + b - 2.0)
            # Accurate Beta median approximation (a, b > 1)
            med_v = (a - 1.0 / 3.0) / (a + b - 2.0 / 3.0)
            l_mode = Line(ax.c2p(mode_v, 0), ax.c2p(mode_v, beta_pdf(mode_v, a, b)), color=GOLD, stroke_width=3.5)
            l_med = Line(ax.c2p(med_v, 0), ax.c2p(med_v, beta_pdf(med_v, a, b)), color=GREEN, stroke_width=3.5)
            l_mean = Line(ax.c2p(mean_v, 0), ax.c2p(mean_v, beta_pdf(mean_v, a, b)), color=RED, stroke_width=3.5)
            return VGroup(fl, cur, l_mode, l_med, l_mean)

        def dyn_txt():
            a, b = a_tr.get_value(), b_tr.get_value()
            mean_v = a / (a + b)
            mode_v = (a - 1.0) / (a + b - 2.0)
            med_v = (a - 1.0 / 3.0) / (a + b - 2.0 / 3.0)
            shape = "Lệch PHẢI: Mode < Median < Mean" if a < b - 1 else ("ĐỐI XỨNG: Ba đường chập làm MỘT!" if abs(a - b) <= 1 else "Lệch TRÁI: Mean < Median < Mode")
            return para(f"Vàng Mode(MAP) = {mode_v:.2f} | Xanh Median = {med_v:.2f} | Đỏ Mean = {mean_v:.2f}\n{shape}", 19, GOLD, y=-3.05, w=7.6)

        live_g = always_redraw(dyn_all)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), FadeIn(live_g), FadeIn(live_t), run_time=1.3)
        self.wait(1.6)
        self.play(a_tr.animate.set_value(8.0), b_tr.animate.set_value(8.0), run_time=3.5, rate_func=smooth)
        self.wait(1.4)
        self.play(a_tr.animate.set_value(10.0), b_tr.animate.set_value(2.0), run_time=3.5, rate_func=smooth)
        self.wait(1.4)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.1, 0])
        form = para("Tổn thất Bình phương → chọn Mean (MMSE) | Tổn thất Tuyệt đối → chọn Median\nTổn thất 0-1 → chọn Mode (MAP). Đuôi lệch kéo Mean rời xa đỉnh nhiều nhất!", 19, GOLD, y=-5.1, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
