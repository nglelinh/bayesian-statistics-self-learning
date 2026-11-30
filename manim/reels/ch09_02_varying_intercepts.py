import json, os
import numpy as np
from common import *

OFFSETS = np.array([-1.5, -0.5, 0.6, 1.4])
COLS = [BLUE, GOLD, GREEN, RED]

class VaryingInterceptsIcc(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Hệ số chặn biến thiên & Chỉ số ICC", 34, GOLD)
        axes = Axes(x_range=[0, 10, 2], y_range=[-2, 22, 5], x_length=7.4, y_length=5.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.8, 0])
        sa_tr = ValueTracker(0.2)
        SIGMA = 1.5
        BETA = 1.2

        def draw_lines():
            sa = sa_tr.get_value()
            g = VGroup()
            for idx, off in enumerate(OFFSETS):
                a_j = 5.0 + sa * off
                g.add(axes.plot(lambda x, a=a_j: a + BETA * x, x_range=[0.3, 9.7], color=COLS[idx], stroke_width=4))
            return g

        def readout():
            sa = sa_tr.get_value()
            icc = (sa**2) / (sa**2 + SIGMA**2)
            return para(f"Độ lệch giữa nhóm σ_α = {sa:.2f}  |  Nhiễu trong nhóm σ = {SIGMA:.1f}\nTương quan nội nhóm ICC = {100*icc:.1f}%", 24, WHITE, y=-3.2)

        self.add(c)
        t0 = start_vo("s1")
        lines_m = always_redraw(draw_lines)
        rd_m = always_redraw(readout)
        self.play(Create(axes), FadeIn(lines_m), FadeIn(rd_m), run_time=1.4)
        self.play(sa_tr.animate.set_value(3.0), run_time=4.0, rate_func=smooth)
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("ICC đo tỷ lệ biến thiên thuộc về cấp nhóm", 32, GREEN))
        self.play(sa_tr.animate.set_value(0.6), run_time=2.5, rate_func=smooth)
        self.play(sa_tr.animate.set_value(2.4), run_time=2.5, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.7, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.2, 0])
        form = para("μᵢ = α_g[i] + βxᵢ   |   ICC = σ_α² / (σ_α² + σ²)\nChung độ dốc β, nhưng mỗi nhóm có nền αⱼ riêng!", 24, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
