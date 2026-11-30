import json, os
import numpy as np
from common import *

rng = np.random.default_rng(9)
V = rng.normal(0, 1.1, 140)
Z = rng.normal(0, 1.0, 140)
THETA = np.clip(np.exp(V / 2) * Z, -4.2, 4.2)

class NealsFunnelReparam(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Phễu Neal: Centered vs. Non-Centered", 34, RED)
        axes = Axes(x_range=[-4.5, 4.5, 1.5], y_range=[-3.5, 3.5, 1], x_length=7.4, y_length=5.6,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.5, 0])
        self.add(c)

        t0 = start_vo("s1")
        self.play(Create(axes), run_time=1.0)
        dots_c = VGroup(*[Dot(axes.c2p(THETA[i], V[i]), radius=0.06, color=RED if V[i] < -1.0 else GOLD) for i in range(len(V))])
        st = para("Centered: θⱼ ~ N(0, τ) — cổ phễu siết chặt khi log(τ) < −1!\nHMC văng divergence đỏ liên tục ở đáy phễu.", 23, RED, y=-3.6)
        self.play(FadeIn(dots_c), FadeIn(st), run_time=1.6)
        # Animate a particle getting stuck/bouncing in the narrow neck
        p_ball = Dot(axes.c2p(0.05, -2.1), radius=0.14, color=WHITE)
        self.add(p_ball)
        for dx, dy in [(0.3, -0.3), (-0.4, 0.2), (0.5, -0.4), (-0.2, 0.1)]:
            self.play(p_ball.animate.shift(RIGHT*dx + UP*dy), Flash(p_ball, color=RED), run_time=0.6)
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Non-Centered: biến phễu thành đám mây tròn!", 32, GREEN))
        dots_nc = VGroup(*[Dot(axes.c2p(Z[i], V[i]), radius=0.06, color=BLUE) for i in range(len(V))])
        st2 = para("Non-Centered: zⱼ ~ N(0, 1),  θⱼ = μ + τ·zⱼ\nHình học đẳng hướng → 0 divergences, ESS tăng vọt!", 23, GREEN, y=-3.6)
        self.play(FadeOut(p_ball), Transform(dots_c, dots_nc), ReplacementTransform(st, st2), run_time=3.2, rate_func=smooth)
        # Smoothly glide particle through clean cloud
        p2 = Dot(axes.c2p(-1.5, -1.2), radius=0.14, color=GOLD)
        tr = TracedPath(p2.get_center, stroke_color=GOLD, stroke_width=4)
        self.add(tr, p2)
        self.play(p2.animate.move_to(axes.c2p(1.4, 1.3)), run_time=2.2, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.5, 0])
        form = para("Cùng một mô hình toán học, khác hình học lấy mẫu!\nGặp divergence ở mô hình phân cấp → thử Non-Centered ngay.", 23, GOLD, y=-5.5)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
