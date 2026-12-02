import json, math, os
import numpy as np
from common import *


class LogLikelihoodStability(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.2 (VIDEO 2/2)",
            "Likelihood vs Log-Likelihood:\nĐỉnh Giữ nguyên — Độ Ổn định Khác hẳn!",
            "Vì sao mọi phần mềm Bayes đều tối ưu trên thang Log",
            hold=2.0,
        )

        mark("s1")
        c = cap("Tăng dữ liệu n = 10 → 100 (tỷ lệ 60% Ngửa): Likelihood sụp về 0!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        n_tr = ValueTracker(10.0)
        xs = np.linspace(0.25, 0.90, 120)

        ax_top = Axes(x_range=[0.25, 0.90, 0.15], y_range=[0, 0.28, 0.1], x_length=7.4, y_length=3.0,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, 2.55, 0])
        ax_bot = Axes(x_range=[0.25, 0.90, 0.15], y_range=[-45, 2, 15], x_length=7.4, y_length=3.0,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.75, 0])
        t_top = para("Thang gốc: L(θ) = θᵏ(1−θ)ⁿ⁻ᵏ  (tụt cực nhanh về 10⁻³⁰!)", 19, RED, y=4.35, w=7.4)
        t_bot = para("Thang Log: log L(θ) − max  (trơn mượt, KHÔNG BAO GIỜ tràn số!)", 19, BLUE, y=0.05, w=7.4)
        xl_b = VGroup(*[Text(f"{x:.2f}", font=FONT, font_size=15, color=DIM).next_to(ax_bot.c2p(x, -45), DOWN, buff=0.12) for x in [0.3, 0.45, 0.6, 0.75, 0.9]])

        def dyn_both():
            n = n_tr.get_value()
            k = 0.6 * n
            # Top: raw likelihood with C(n,k) ~ peak = 1 / sqrt(2*pi*n*0.24)
            log_c = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
            p_top = [ax_top.c2p(x, min(0.27, math.exp(log_c + k * math.log(x) + (n - k) * math.log(1 - x)))) for x in xs]
            # Bottom: shifted log-likelihood (0 at peak theta=0.6)
            log_pk = k * math.log(0.6) + (n - k) * math.log(0.4)
            p_bot = [ax_bot.c2p(x, max(-44.0, k * math.log(x) + (n - k) * math.log(1 - x) - log_pk)) for x in xs]
            c1 = VMobject(color=RED, stroke_width=4).set_points_smoothly(p_top)
            c2 = VMobject(color=BLUE, stroke_width=4).set_points_smoothly(p_bot)
            mle1 = DashedLine(ax_top.c2p(0.6, 0), ax_top.c2p(0.6, 0.26), color=GOLD, stroke_width=2)
            mle2 = DashedLine(ax_bot.c2p(0.6, -45), ax_bot.c2p(0.6, 0), color=GOLD, stroke_width=2)
            return VGroup(mle1, mle2, c1, c2)

        def dyn_stat():
            n = n_tr.get_value()
            k = 0.6 * n
            raw_pk = (0.6**k) * (0.4**(n - k))
            log_pk = k * math.log(0.6) + (n - k) * math.log(0.4)
            return para(f"n = {int(round(n))}  |  θᵏ(1−θ)ⁿ⁻ᵏ tại đỉnh = {raw_pk:.1e}  |  log L = {log_pk:.1f}\nCả hai thang đều có ĐỈNH MLE tại đúng θ = 0.60!", 19, GOLD, y=-4.75, w=7.6)

        live_b = always_redraw(dyn_both)
        live_s = always_redraw(dyn_stat)

        self.play(Create(ax_top), Create(ax_bot), FadeIn(t_top), FadeIn(t_bot), FadeIn(xl_b), FadeIn(live_b), FadeIn(live_s), run_time=1.3)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(40.0), run_time=3.0, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(100.0), run_time=3.5, rate_func=smooth)
        self.wait(2.2)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
