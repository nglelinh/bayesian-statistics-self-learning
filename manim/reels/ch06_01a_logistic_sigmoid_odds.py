import json, math, os
import numpy as np
from common import *


class LogisticSigmoidOdds(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 06 · BÀI 6.1",
            "Hồi quy Logistic:\nÉp Đường thẳng vào Sigmoid (0, 1) & Tỷ số Odds",
            "Tại sao không dùng hồi quy tuyến tính cho kết quả Đậu / Trượt?",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Hồi quy tuyến tính bị lố ra ngoài [0%, 100%] — Sigmoid giữ chặt!", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 10, 2], y_range=[-0.3, 1.3, 0.5], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x}h", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, -0.3), DOWN, buff=0.12) for x in [0, 2, 4, 6, 8, 10]])
        l0 = DashedLine(ax.c2p(0, 0), ax.c2p(10, 0), color=DIM, stroke_width=2)
        l1 = DashedLine(ax.c2p(0, 1), ax.c2p(10, 1), color=DIM, stroke_width=2)
        pts_d = [(0.8, 0), (1.5, 0), (2.3, 0), (3.4, 0), (4.5, 0), (5.2, 1), (6.1, 1), (7.0, 1), (8.2, 1), (9.1, 1)]
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.10, color=RED if y == 0 else GREEN) for x, y in pts_d])
        ols_l = Line(ax.c2p(0, -0.22), ax.c2p(10, 1.24), color=RED, stroke_width=3.5)
        sig_c = ax.plot(lambda x: 1.0 / (1.0 + math.exp(-1.1 * (x - 4.8))), x_range=[0.1, 9.9], color=BLUE, stroke_width=4.5)

        st = para("Đường ĐỎ (tuyến tính) dự báo xác suất < 0% hoặc > 100% — vô lý!\nĐường XANH (Sigmoid p = σ(α + βx)) uốn chữ S mượt mà, luôn nằm trong (0, 1)!", 19, BLUE, y=-2.85, w=7.6)

        self.play(Create(ax), FadeIn(xl), Create(l0), Create(l1), FadeIn(dots), Create(ols_l), FadeIn(st), run_time=2.0)
        self.wait(1.4)
        self.play(Create(sig_c), run_time=2.0)
        self.wait(1.6)

        # Act 2: Sweep x (study hours) from 2h -> 8h and watch Log-Odds -> Odds -> Probability!
        mark("s2")
        c = swap_cap(self, c, cap("2. Diễn giải β: Tăng 1 giờ học nhân Odds thêm e^β!", 22, GREEN))
        h_tr = ValueTracker(2.0)

        def dyn_pt():
            h = h_tr.get_value()
            p = 1.0 / (1.0 + math.exp(-1.1 * (h - 4.8)))
            return Dot(ax.c2p(h, p), radius=0.14, color=GOLD)

        def dyn_readout():
            h = h_tr.get_value()
            logit = 1.1 * (h - 4.8)
            odds = math.exp(logit)
            p = 1.0 / (1.0 + math.exp(-logit))
            return para(f"Học {h:.1f} giờ  →  Log-Odds = {logit:+.2f}  |  Odds = {odds:.2f} : 1  |  P(Đậu) = {p*100:.1f}%", 19, GOLD, y=-2.85, w=7.6)

        live_pt = always_redraw(dyn_pt)
        live_ro = always_redraw(dyn_readout)
        self.play(FadeIn(live_pt), ReplacementTransform(st, live_ro), run_time=0.8)
        self.play(h_tr.animate.set_value(8.0), run_time=4.5, rate_func=smooth)
        self.wait(1.4)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("logit(p) = log(p/(1−p)) = α + β·x   ⇒   y ~ Bernoulli(p)\nHệ số β = +1.1 nghĩa là mỗi giờ học thêm nhân Odds đậu lên e¹·¹ ≈ 3.0 lần!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
