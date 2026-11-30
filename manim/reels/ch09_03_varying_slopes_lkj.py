import json, os
import numpy as np
from common import *

COLS = [BLUE, GOLD, GREEN, RED]

class VaryingSlopesLkj(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Hệ số góc biến thiên & Prior LKJ(η)", 34, GOLD)
        ax_top = Axes(x_range=[-1, 1, 0.5], y_range=[0, 1.5, 0.5], x_length=7.2, y_length=2.8,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, 2.8, 0])
        ax_bot = Axes(x_range=[0, 10, 2], y_range=[0, 20, 5], x_length=7.2, y_length=3.3,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.6, 0])

        eta_tr = ValueTracker(1.0)
        rho_tr = ValueTracker(0.0)

        def lkj_curve():
            eta = eta_tr.get_value()
            r_g = np.linspace(-0.98, 0.98, 120)
            d = (1 - r_g**2)**(eta - 1)
            norm = np.trapezoid(d, r_g)
            return ax_top.plot(lambda r: ((1 - r**2)**(eta - 1)) / norm, x_range=[-0.97, 0.97], color=GOLD, stroke_width=4)

        def slope_lines():
            rho = rho_tr.get_value()
            alphas = [11.0, 8.5, 6.0, 3.5]
            z_a = [1.2, 0.4, -0.4, -1.2]
            g = VGroup()
            for i in range(4):
                b_j = 1.0 + 0.7 * rho * z_a[i]
                g.add(ax_bot.plot(lambda x, a=alphas[i], b=b_j: a + b * x, x_range=[0.2, 9.8], color=COLS[i], stroke_width=4))
            return g

        rd = always_redraw(lambda: para(
            f"Prior LKJ(η = {eta_tr.get_value():.1f})   |   Tương quan (αⱼ, βⱼ): ρ = {rho_tr.get_value():+.2f}",
            24, WHITE, y=-4.2
        ))

        self.add(c)
        t0 = start_vo("s1")
        lkj_m = always_redraw(lkj_curve)
        slp_m = always_redraw(slope_lines)
        self.play(Create(ax_top), Create(ax_bot), FadeIn(lkj_m), FadeIn(slp_m), FadeIn(rd), run_time=1.4)
        self.play(eta_tr.animate.set_value(2.0), run_time=2.0)
        self.play(eta_tr.animate.set_value(6.0), run_time=2.2)
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Đổi tương quan ρ từ 0 → −0.85 → +0.85", 33, BLUE))
        self.play(rho_tr.animate.set_value(-0.85), run_time=2.8, rate_func=smooth)
        self.wait(0.6)
        self.play(rho_tr.animate.set_value(0.85), run_time=2.8, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.6, 0])
        form = para("(αⱼ, βⱼ) ~ MvNormal(μ, Σ),   R ~ LKJ(η = 2)\nMượn sức mạnh chéo giữa hệ số chặn và hệ số góc!", 23, GOLD, y=-5.6)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
