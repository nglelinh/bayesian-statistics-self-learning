import json, math, os
import numpy as np
from common import *


class Lab3PdfCdfPpf(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 12 · LAB 3",
            "Phân phối Liên tục trong SciPy:\nPDF · CDF (Tích lũy) · PPF (Phân vị Ngược)",
            "Giải mã 3 hàm cốt lõi của scipy.stats trên N(100, 15²)",
            hold=2.0,
        )

        mark("s1")
        c = cap("Kéo điểm x trên N(100, 15²): Xem Diện tích CDF và Ngược lại PPF!", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        x_tr = ValueTracker(85.0)
        ax = Axes(x_range=[55, 145, 15], y_range=[0, 0.032, 0.01], x_length=7.4, y_length=4.6,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(str(x), font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [55, 70, 85, 100, 115, 130, 145]])
        xs = np.linspace(56, 144, 140)
        pdf = lambda x: math.exp(-0.5 * ((x - 100.0) / 15.0) ** 2) / (15.0 * math.sqrt(2 * math.pi))
        cdf = lambda x: 0.5 * (1.0 + math.erf((x - 100.0) / (15.0 * math.sqrt(2.0))))
        curve = VMobject(color=BLUE, stroke_width=4.2).set_points_smoothly([ax.c2p(x, pdf(x)) for x in xs])

        def dyn_area():
            xv = x_tr.get_value()
            sub_x = [x for x in xs if x <= xv] + [xv]
            pts = [ax.c2p(x, pdf(x)) for x in sub_x]
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xv, 0), color=GREEN, fill_color=GREEN, fill_opacity=0.35, stroke_width=0)
            vl = Line(ax.c2p(xv, 0), ax.c2p(xv, pdf(xv)), color=GOLD, stroke_width=3.5)
            return VGroup(fl, vl)

        def dyn_ro():
            xv = x_tr.get_value()
            return para(f"x = {xv:.1f}  |  PDF = {pdf(xv):.4f}  |  CDF P(X ≤ x) = {cdf(xv)*100:.1f}%\nPPF({cdf(xv):.2f}) = {xv:.1f}  (Tìm ngược mốc x từ diện tích!)", 19, GOLD, y=-2.85, w=7.6)

        live_a = always_redraw(dyn_area)
        live_r = always_redraw(dyn_ro)

        self.play(Create(ax), FadeIn(xl), Create(curve), FadeIn(live_a), FadeIn(live_r), run_time=1.4)
        self.play(x_tr.animate.set_value(124.7), run_time=4.5, rate_func=smooth)
        self.wait(1.4)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("• norm.pdf(x): Chiều cao mật độ (KHÔNG phải xác suất)\n• norm.cdf(x): Diện tích bên trái P(X ≤ x)  |  norm.ppf(q): Ngưỡng cắt ở phân vị q!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
