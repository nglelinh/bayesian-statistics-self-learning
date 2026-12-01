import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(5.5, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class BayesianEngineLife(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · GIỚI THIỆU KHÓA HỌC",
            "Cỗ máy Bayes:\nPrior × Likelihood → Posterior",
            "Hậu nghiệm hôm nay là Tiên nghiệm ngày mai",
            hold=2.0,
        )

        mark("s1")
        c = cap("Cập nhật niềm tin bằng dữ liệu: 3 bước liên hoàn", 26, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 5.5, 1], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.0, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        xs = np.linspace(0.01, 0.99, 120)

        # Prior Beta(2, 2)
        p_pts = [ax.c2p(x, beta_pdf(x, 2, 2)) for x in xs]
        p_curve = VMobject(color=BLUE, stroke_width=4.5).set_points_smoothly(p_pts)
        p_fill = Polygon(ax.c2p(xs[0], 0), *p_pts, ax.c2p(xs[-1], 0), color=BLUE, fill_color=BLUE, fill_opacity=0.25, stroke_width=0)
        st = para("Bước 1 — PRIOR Beta(2, 2): Ban đầu ta đoán đồng xu gần công bằng (θ ≈ 0.5)", 20, BLUE, y=-2.85, w=7.6)
        self.play(Create(ax), FadeIn(xl), FadeIn(p_fill), Create(p_curve), FadeIn(st), run_time=1.8)
        self.wait(1.4)

        # Likelihood 7 Heads / 10 flips (scaled cleanly)
        mark("s2")
        l_vals = [(x**7) * ((1 - x)**3) for x in xs]
        l_max = max(l_vals)
        l_pts = [ax.c2p(x, 3.6 * v / l_max) for x, v in zip(xs, l_vals)]
        l_curve = VMobject(color=GREEN, stroke_width=4.5).set_points_smoothly(l_pts)
        st2 = para("Bước 2 — LIKELIHOOD (7 Ngửa / 10 lần tung): Dữ liệu kéo mạnh về θ = 0.70!", 20, GREEN, y=-2.85, w=7.6)
        self.play(Create(l_curve), ReplacementTransform(st, st2), run_time=1.8)
        st = st2
        self.wait(1.4)

        # Posterior Beta(9, 5)
        mark("s3")
        post_pts = [ax.c2p(x, beta_pdf(x, 9, 5)) for x in xs]
        post_curve = VMobject(color=GOLD, stroke_width=5).set_points_smoothly(post_pts)
        post_fill = Polygon(ax.c2p(xs[0], 0), *post_pts, ax.c2p(xs[-1], 0), color=GOLD, fill_color=GOLD, fill_opacity=0.30, stroke_width=0)
        st3 = para("Bước 3 — POSTERIOR Beta(9, 5): Thỏa hiệp mượt mà giữa Prior (0.5) & Dữ liệu (0.7) → E[θ] = 0.64!", 20, GOLD, y=-2.85, w=7.6)
        self.play(FadeIn(post_fill), Create(post_curve), ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        self.wait(1.6)

        # Sequential update: add 10 more flips (8 Heads, 2 Tails) -> Beta(17, 7)!
        mark("s4")
        c = swap_cap(self, c, cap("Hậu nghiệm hôm nay → Tiên nghiệm ngày mai!", 27, GREEN))
        a_tr, b_tr = ValueTracker(9.0), ValueTracker(5.0)
        self.play(FadeOut(p_fill), FadeOut(p_curve), FadeOut(l_curve), FadeOut(post_fill), FadeOut(post_curve), run_time=0.6)

        def dyn_post():
            a, b = a_tr.get_value(), b_tr.get_value()
            pts = [ax.c2p(x, beta_pdf(x, a, b)) for x in xs]
            cur = VMobject(color=GOLD, stroke_width=5).set_points_smoothly(pts)
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), color=GOLD, fill_color=GOLD, fill_opacity=0.30, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_lbl():
            a, b = a_tr.get_value(), b_tr.get_value()
            return para(f"Đợt dữ liệu mới (+8 Ngửa, +2 Sấp): Beta({a:.1f}, {b:.1f}) | E[θ] = {a/(a+b):.2f}\nCàng nhiều dữ liệu, đường hậu nghiệm càng nhọn và chắc chắn hơn!", 20, GOLD, y=-2.85, w=7.6)

        live_p = always_redraw(dyn_post)
        live_l = always_redraw(dyn_lbl)
        self.play(FadeIn(live_p), ReplacementTransform(st, live_l), run_time=0.8)
        self.play(a_tr.animate.set_value(17.0), b_tr.animate.set_value(7.0), run_time=4.0, rate_func=smooth)
        self.wait(1.2)
        self.play(a_tr.animate.set_value(32.0), b_tr.animate.set_value(12.0), run_time=3.5, rate_func=smooth)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.0, 0])
        form = para("p(θ | D) ∝ p(D | θ) · p(θ)\nTư duy Bayes = Cập nhật độ hợp lý liên tục mỗi khi có bằng chứng mới!", 20, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.2)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
