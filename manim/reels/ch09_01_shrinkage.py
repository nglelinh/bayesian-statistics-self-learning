import json, os
import numpy as np
from common import *

NS = np.array([5, 8, 12, 15, 25, 40, 80, 120], dtype=float)
RAW = np.array([0.80, 0.25, 0.67, 0.33, 0.56, 0.45, 0.52, 0.49])
MU = 0.50

class HierarchicalShrinkage(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Mô hình phân cấp: Hiệu ứng Co cụm", 34, GOLD)
        axes = Axes(x_range=[0.5, 8.5, 1], y_range=[0.1, 0.95, 0.2], x_length=7.4, y_length=5.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.7, 0])
        pop_line = DashedLine(axes.c2p(0.6, MU), axes.c2p(8.4, MU), color=GREEN, stroke_width=3)
        pop_lbl = para("Trung bình quần thể μ = 0.50", 23, GREEN, y=4.2)
        raw_dots = VGroup(*[Dot(axes.c2p(i+1, RAW[i]), radius=0.10, color=RED) for i in range(8)])
        n_lbls = VGroup(*[Text(f"n={int(NS[i])}", font=FONT, font_size=18, color=DIM).next_to(raw_dots[i], UP, buff=0.12) for i in range(8)])
        self.add(c)

        t0 = start_vo("s1")
        self.play(Create(axes), Create(pop_line), FadeIn(pop_lbl), FadeIn(raw_dots), FadeIn(n_lbls), run_time=1.6)
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Partial Pooling: nhóm ít mẫu co mạnh nhất", 32, BLUE))
        k_tr = ValueTracker(0.0)
        def make_shrunk():
            k = k_tr.get_value()
            g = VGroup()
            for i in range(8):
                sh = (RAW[i]*NS[i] + MU*k) / (NS[i] + k)
                p0 = axes.c2p(i+1, RAW[i])
                p1 = axes.c2p(i+1, sh)
                if abs(sh - RAW[i]) > 0.015:
                    g.add(Line(p0, p1, color=GOLD, stroke_width=3))
                g.add(Dot(p1, radius=0.11, color=BLUE))
            return g
        def readout():
            k = k_tr.get_value()
            g1 = (RAW[0]*NS[0] + MU*k) / (NS[0] + k)
            g8 = (RAW[7]*NS[7] + MU*k) / (NS[7] + k)
            return para(f"Độ tập trung quần thể κ = {k:.1f}\nG1 (n=5): 80.0% → {100*g1:.1f}%   |   G8 (n=120): 49.2% → {100*g8:.1f}%", 23, WHITE, y=-3.2)

        sh_m = always_redraw(make_shrunk)
        rd_m = always_redraw(readout)
        self.add(sh_m, rd_m)
        self.play(k_tr.animate.set_value(12.0), run_time=3.5, rate_func=smooth)
        self.wait(0.8)
        self.play(k_tr.animate.set_value(35.0), run_time=2.5, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.7, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.2, 0])
        form = para("θ̂ⱼ = (kⱼ + κμ) / (nⱼ + κ)\nChia sẻ thông tin giúp chống nhiễu mẫu nhỏ cực hiệu quả!", 24, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
