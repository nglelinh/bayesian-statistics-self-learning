import json, os
import numpy as np
from common import *

class VariationalElbo(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Suy luận Biến phân (VI) & Cực đại ELBO", 34, GOLD)
        axes = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=6.6, y_length=5.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.8, 0])
        # True correlated tilted posterior contours
        true_e1 = Ellipse(width=4.6, height=1.5, color=BLUE, stroke_width=4).rotate(PI/4).move_to(axes.c2p(0.4, 0.4))
        true_e2 = Ellipse(width=2.8, height=0.9, color=BLUE, stroke_width=3, stroke_opacity=0.7).rotate(PI/4).move_to(axes.c2p(0.4, 0.4))
        self.add(c)

        t0 = start_vo("s1")
        self.play(Create(axes), Create(true_e1), Create(true_e2), run_time=1.5)
        prog = ValueTracker(0.0)
        def vi_ellipse():
            u = prog.get_value()
            cx = -1.6 + 2.0 * u
            cy = -1.3 + 1.7 * u
            w = 3.2 - 1.55 * u
            h = 3.0 - 1.35 * u
            return DashedVMobject(Ellipse(width=w, height=h, color=RED, stroke_width=4).move_to(axes.c2p(cx, cy)), num_dashes=24)
        def elbo_rd():
            u = prog.get_value()
            elbo = -18.5 + 14.2 * (1 - np.exp(-3.2 * u))
            kl = 14.5 * np.exp(-3.2 * u) + 0.8
            return para(f"Tối ưu gradient ascent: bước {int(u*100)}%\nELBO = {elbo:+.2f} (tăng dần)   |   KL(q ∥ p) = {kl:.2f} (giảm dần)", 23, WHITE, y=-3.2)

        vi_m = always_redraw(vi_ellipse)
        rd_m = always_redraw(elbo_rd)
        self.add(vi_m, rd_m)
        self.play(prog.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Lưu ý: Mean-Field VI đánh giá thấp phương sai!", 31, RED))
        note = para("Hình tròn đỏ lọt gọn vào lõi để né vùng p ≈ 0 → bỏ sót đuôi!", 24, RED, y=-4.2)
        self.play(FadeIn(note), run_time=0.8)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.5, 0])
        form = para("max ELBO(φ)  ⇔  min KL(q_φ(θ) ∥ p(θ | y))\nRất nhanh cho dữ liệu lớn (ADVI trong PyMC)!", 23, GOLD, y=-5.5)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
