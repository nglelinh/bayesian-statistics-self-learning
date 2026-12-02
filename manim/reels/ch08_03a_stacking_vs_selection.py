import json, math, os
import numpy as np
from common import *


class StackingVsSelection(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 08 · BÀI 8.3",
            "Chọn 1 Mô hình vs Trộn Mô hình (Stacking):\nĐừng Bỏ Trứng vào Một Giỏ!",
            "Kết hợp nhiều mô hình giúp giảm Sai số Dự báo & Phản ánh Bất định",
            hold=2.0,
        )

        mark("s1")
        c = cap("Khi Mô hình 1 và Mô hình 2 ngang tài nhau (ΔELPD < 2·SE)...", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 10, 2], y_range=[0, 0.55, 0.1], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xs = np.linspace(0.2, 9.8, 120)
        f1 = lambda x: math.exp(-0.5 * ((x - 3.6) / 0.9) ** 2) / (0.9 * math.sqrt(2 * math.pi))
        f2 = lambda x: math.exp(-0.5 * ((x - 6.4) / 0.9) ** 2) / (0.9 * math.sqrt(2 * math.pi))

        c1 = VMobject(color=BLUE, stroke_width=3.5).set_points_smoothly([ax.c2p(x, f1(x)) for x in xs])
        c2 = VMobject(color=RED, stroke_width=3.5).set_points_smoothly([ax.c2p(x, f2(x)) for x in xs])

        w_tr = ValueTracker(1.0)  # 1.0 = select Model 1 only; 0.65 = Stacking 65% M1 + 35% M2!

        def dyn_mix():
            w = w_tr.get_value()
            pts = [ax.c2p(x, w * f1(x) + (1.0 - w) * f2(x)) for x in xs]
            cur = VMobject(color=GOLD, stroke_width=4.8).set_points_smoothly(pts)
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), color=GOLD, fill_color=GOLD, fill_opacity=0.28, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_lbl():
            w = w_tr.get_value()
            if w > 0.9:
                msg = "Chọn cứng 100% Mô hình 1 (Selection): Bỏ quên hẳn kịch bản Đỏ!"
            else:
                msg = f"Stacking ({int(w*100)}% M₁ + {int((1-w)*100)}% M₂): Bao trọn CẢ HAI kịch bản hợp lý!"
            return para(msg, 19, GOLD, y=-2.85, w=7.6)

        live_m = always_redraw(dyn_mix)
        live_l = always_redraw(dyn_lbl)

        self.play(Create(ax), Create(c1), Create(c2), FadeIn(live_m), FadeIn(live_l), run_time=1.8)
        self.wait(1.6)
        self.play(w_tr.animate.set_value(0.65), run_time=3.5, rate_func=smooth)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("3 Chiến lược Chương 08:\n1. Chọn 1 (khi ΔELPD > 2·SE)  |  2. Stacking (khi ngang ngửa)  |  3. Mở rộng mô hình!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
