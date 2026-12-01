import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(9.5, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class PriorStrengthTugOfWar(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.3 (ĐỘ MẠNH CỦA PRIOR)",
            "Prior Yếu vs Prior Mạnh:\nAi thắng khi Dữ liệu tăng từ 5 → 100?",
            "Dữ liệu ít: Prior dẫn dắt | Dữ liệu lớn: Dữ liệu quyết định",
            hold=2.0,
        )

        mark("s1")
        c = cap("Cùng dữ liệu thật (80% Ngửa): Prior Yếu vs Prior Mạnh phản ứng ra sao?", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        n_tr = ValueTracker(0.0)
        xs = np.linspace(0.01, 0.99, 130)

        # Top axis: Weak prior Beta(2, 2); Bottom axis: Strong prior Beta(20, 20)
        ax_top = Axes(x_range=[0, 1, 0.2], y_range=[0, 9.5, 3], x_length=7.4, y_length=3.1,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, 2.55, 0])
        ax_bot = Axes(x_range=[0, 1, 0.2], y_range=[0, 9.5, 3], x_length=7.4, y_length=3.1,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.75, 0])
        t_top = para("PRIOR YẾU: Beta(2, 2) — Cởi mở, nghe theo dữ liệu ngay!", 19, BLUE, y=4.4, w=7.4)
        t_bot = para("PRIOR MẠNH: Beta(20, 20) — Rất tin θ = 0.5, kháng cự dữ liệu nhỏ!", 19, RED, y=0.1, w=7.4)
        xl_b = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=15, color=DIM).next_to(ax_bot.c2p(x, 0), DOWN, buff=0.12) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])

        def dyn_pair():
            n = n_tr.get_value()
            h, t = 0.80 * n, 0.20 * n
            p1 = [ax_top.c2p(x, beta_pdf(x, 2 + h, 2 + t)) for x in xs]
            p2 = [ax_bot.c2p(x, beta_pdf(x, 20 + h, 20 + t)) for x in xs]
            c1 = VMobject(color=BLUE, stroke_width=4).set_points_smoothly(p1)
            f1 = Polygon(ax_top.c2p(xs[0], 0), *p1, ax_top.c2p(xs[-1], 0), color=BLUE, fill_color=BLUE, fill_opacity=0.28, stroke_width=0)
            c2 = VMobject(color=RED, stroke_width=4).set_points_smoothly(p2)
            f2 = Polygon(ax_bot.c2p(xs[0], 0), *p2, ax_bot.c2p(xs[-1], 0), color=RED, fill_color=RED, fill_opacity=0.28, stroke_width=0)
            l1 = DashedLine(ax_top.c2p(0.8, 0), ax_top.c2p(0.8, 9.0), color=GOLD, stroke_width=2)
            l2 = DashedLine(ax_bot.c2p(0.8, 0), ax_bot.c2p(0.8, 9.0), color=GOLD, stroke_width=2)
            return VGroup(l1, l2, f1, c1, f2, c2)

        def dyn_stat():
            n = n_tr.get_value()
            h, t = 0.80 * n, 0.20 * n
            m_weak = (2 + h) / (4 + n)
            m_strong = (20 + h) / (40 + n)
            return para(f"Dữ liệu (80% Ngửa): n = {int(round(n))}\nPrior yếu → E[θ] = {m_weak:.2f}   |   Prior mạnh → E[θ] = {m_strong:.2f}", 20, GOLD, y=-4.55, w=7.6)

        live_p = always_redraw(dyn_pair)
        live_s = always_redraw(dyn_stat)

        self.play(Create(ax_top), Create(ax_bot), FadeIn(t_top), FadeIn(t_bot), FadeIn(xl_b), FadeIn(live_p), FadeIn(live_s), run_time=1.3)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(10.0), run_time=2.8, rate_func=smooth)
        self.wait(1.2)
        self.play(n_tr.animate.set_value(40.0), run_time=3.0, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(120.0), run_time=3.2, rate_func=smooth)
        self.wait(2.2)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
