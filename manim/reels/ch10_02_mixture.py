import json, os
import numpy as np
from scipy import stats
from common import *

class MixtureResponsibilities(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Mô hình Hỗn hợp Bayes & Xác suất Cụm", 34, GOLD)
        axes = Axes(x_range=[-3, 9, 2], y_range=[0, 0.30, 0.1], x_length=7.4, y_length=4.4,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.4, 0])
        c1 = axes.plot(lambda x: 0.4*stats.norm.pdf(x, 0.5, 1.0), x_range=[-2.8, 8.8], color=BLUE, stroke_width=3.5)
        c2 = axes.plot(lambda x: 0.6*stats.norm.pdf(x, 5.0, 1.3), x_range=[-2.8, 8.8], color=RED, stroke_width=3.5)
        ctot = axes.plot(lambda x: 0.4*stats.norm.pdf(x, 0.5, 1.0) + 0.6*stats.norm.pdf(x, 5.0, 1.3),
                         x_range=[-2.8, 8.8], color=WHITE, stroke_width=4.5)
        self.add(c)

        t0 = start_vo("s1")
        self.play(Create(axes), Create(c1), Create(c2), run_time=1.6)
        self.play(Create(ctot), run_time=1.0)
        end_vo("s1", t0)

        # S2: Sliding probe y from -1 to 7 with live responsibility bars
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Trượt điểm y: xem xác suất thuộc từng cụm", 32, BLUE))
        y_tr = ValueTracker(-0.5)
        probe = always_redraw(lambda: DashedLine(
            axes.c2p(y_tr.get_value(), 0), axes.c2p(y_tr.get_value(), 0.28), color=GOLD, stroke_width=3.5
        ))
        def resp_panel():
            yv = y_tr.get_value()
            w1 = 0.4 * stats.norm.pdf(yv, 0.5, 1.0)
            w2 = 0.6 * stats.norm.pdf(yv, 5.0, 1.3)
            p1 = w1 / (w1 + w2 + 1e-12); p2 = 1.0 - p1
            b1 = Rectangle(width=max(0.05, 5.6*p1), height=0.45, fill_color=BLUE, fill_opacity=0.85, stroke_width=0).move_to([-2.8 + 2.8*p1, -2.5, 0])
            b2 = Rectangle(width=max(0.05, 5.6*p2), height=0.45, fill_color=RED, fill_opacity=0.85, stroke_width=0).move_to([-2.8 + 2.8*p2, -3.2, 0])
            t1 = para(f"y = {yv:.2f}  →  P(Cụm 1 | y) = {100*p1:4.1f}%  |  P(Cụm 2 | y) = {100*p2:4.1f}%", 24, GOLD, y=-1.75)
            return VGroup(t1, b1, b2)

        rp = always_redraw(resp_panel)
        self.add(probe, rp)
        self.play(y_tr.animate.set_value(2.5), run_time=3.0, rate_func=smooth)
        self.wait(1.0)
        self.play(y_tr.animate.set_value(6.0), run_time=3.0, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.7, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.2, 0])
        form = para("p(y) = ∑ πₖ N(y | μₖ, σₖ²),   ràng buộc μ₁ < μ₂\nBáo trung thực độ mơ hồ ranh giới (vd y=2.5: 43% vs 57%)!", 23, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
