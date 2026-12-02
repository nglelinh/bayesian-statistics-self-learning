import json, math, os
import numpy as np
from common import *


def beta_binom_pmf(k, n, a, b):
    log_p = (
        math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
        + math.lgamma(k + a) + math.lgamma(n - k + b) - math.lgamma(n + a + b)
        - (math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b))
    )
    return math.exp(log_p)


class PosteriorPredictiveSpread(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.4 (VIDEO 2/2)",
            "Dự báo Hậu nghiệm (Posterior Predictive):\nTại sao luôn Rộng hơn Cắm 1 Điểm θ̂?",
            "Gộp cả bất định của tham số θ lẫn nhiễu ngẫu nhiên tương lai",
            hold=2.0,
        )

        mark("s1")
        c = cap("Dự báo 10 lần tung MỚI từ hậu nghiệm Beta(9, 5) (Mean = 0.64)", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[-0.6, 10.6, 1], y_range=[0, 0.30, 0.05], x_length=7.4, y_length=5.2,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.85, 0])
        xl = VGroup(*[Text(str(k), font=FONT, font_size=16, color=DIM).next_to(ax.c2p(k, 0), DOWN, buff=0.14) for k in range(11)])

        # Plug-in Binomial(10, 9/14) vs True Posterior Predictive Beta-Binomial(10, 9, 5)
        p_hat = 9.0 / 14.0
        plug_p = [math.comb(10, k) * (p_hat**k) * ((1 - p_hat)**(10 - k)) for k in range(11)]
        ppd_p = [beta_binom_pmf(k, 10, 9, 5) for k in range(11)]

        b_plug = VGroup()
        b_ppd = VGroup()
        for k in range(11):
            h1 = max(0.03, plug_p[k] * (5.2 / 0.30))
            h2 = max(0.03, ppd_p[k] * (5.2 / 0.30))
            r1 = Rectangle(width=0.28, height=h1, color=BLUE, fill_color=BLUE, fill_opacity=0.80).move_to(ax.c2p(k - 0.16, 0) + UP * (h1 / 2))
            r2 = Rectangle(width=0.28, height=h2, color=GOLD, fill_color=GOLD, fill_opacity=0.85).move_to(ax.c2p(k + 0.16, 0) + UP * (h2 / 2))
            b_plug.add(r1); b_ppd.add(r2)

        st1 = para("Xanh = Cắm cứng 1 điểm θ̂ = 0.64 → Quá tự tin, đuôi k ≤ 3 hoặc k ≥ 9 bị đánh giá quá thấp!", 19, BLUE, y=-3.05, w=7.6)
        self.play(Create(ax), FadeIn(xl), LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in b_plug], lag_ratio=0.08), FadeIn(st1), run_time=2.2)
        self.wait(1.6)

        mark("s2")
        st2 = para("Vàng = Posterior Predictive (trung bình hóa trên TOÀN BỘ hậu nghiệm Beta(9, 5))!\nĐỉnh thấp hơn, hai ĐUÔI DÀY HƠN → phản ánh trung thực rủi ro tương lai!", 19, GOLD, y=-3.05, w=7.6)
        self.play(LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in b_ppd], lag_ratio=0.08), ReplacementTransform(st1, st2), run_time=2.2)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.1, 0])
        form = para("p(ỹ | y) = ∫ p(ỹ | θ) · p(θ | y) dθ\nKhông bao giờ giả vờ biết chắc θ — hãy lan truyền toàn bộ bất định sang dự báo!", 19, GOLD, y=-5.1, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
