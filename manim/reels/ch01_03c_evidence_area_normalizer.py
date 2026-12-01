import json, math, os
import numpy as np
from common import *


class EvidenceAreaNormalizer(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.3 (VAI TRÒ CỦA EVIDENCE)",
            "Mẫu số P(D) trong Định lý Bayes:\nVì sao phải Chia cho Diện tích?",
            "Biến đường cong thô Prior × Likelihood thành Phân phối chuẩn",
            hold=2.0,
        )

        mark("s1")
        c = cap("Bước 1: Nhân trực tiếp Prior × Likelihood → Diện tích KHÔNG bằng 1!", 22, BLUE)
        self.play(FadeIn(c), run_time=0.5)

        # Prior Beta(2,2): 6*x*(1-x), Likelihood: x^4 * (1-x)^2 (4 Heads / 6 flips)
        # Integral of 6*x^5*(1-x)^3 on [0,1] = 6 * 5! * 3! / 9! = 6 * 120 * 6 / 362880 = 0.011905
        # Scale up x10 visually or use Binomial coeff C(6,4)=15 so P(D) = 15 * 0.011905 = 0.1786!
        xs = np.linspace(0.005, 0.995, 140)
        unnorm = [15.0 * 6.0 * (x**5) * ((1 - x)**3) for x in xs]  # exact Prior(x) * Binom(4|6, x)
        evidence = 15.0 * 6.0 * math.factorial(5) * math.factorial(3) / math.factorial(9)  # 0.17857
        scale_tr = ValueTracker(1.0)  # morphs from 1.0 -> 1.0 / evidence (= 5.6)!

        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 3.2, 0.5], x_length=7.4, y_length=5.2,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])

        def dyn_curve():
            sc = scale_tr.get_value()
            pts = [ax.c2p(x, min(3.15, u * sc)) for x, u in zip(xs, unnorm)]
            col = BLUE if sc < 2.0 else GOLD
            cur = VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), color=col, fill_color=col, fill_opacity=0.32, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_area():
            sc = scale_tr.get_value()
            area = evidence * sc
            col = RED if area < 0.98 else GREEN
            tag = "Chưa chuẩn hóa (chưa phải phân phối!)" if area < 0.98 else "ĐÃ CHUẨN HÓA: Tổng xác suất = 1.000!"
            return para(f"Diện tích dưới đường cong = {area:.3f}   (hệ số nhân ×{sc:.2f})\n{tag}", 20, col, y=-3.05, w=7.6)

        live_c = always_redraw(dyn_curve)
        live_a = always_redraw(dyn_area)

        self.play(Create(ax), FadeIn(xl), FadeIn(live_c), FadeIn(live_a), run_time=1.3)
        self.wait(1.8)

        # Inflate curve by dividing by Evidence P(D) = 0.179 (multiplying height by 5.6x!)
        mark("s2")
        c = swap_cap(self, c, cap("Bước 2: Chia cho Evidence P(D) = 0.179 → Diện tích phồng lên ĐÚNG 1!", 21, GOLD))
        self.play(scale_tr.animate.set_value(1.0 / evidence), run_time=4.0, rate_func=smooth)
        self.wait(1.6)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.1, 0])
        form = para("Evidence P(D) = ∫ P(D | θ)·P(θ) dθ chỉ là hằng số không phụ thuộc θ!\nNhờ đó hình dáng hậu nghiệm nằm ở tử số, còn P(D) chỉ bơm diện tích về đúng 1!", 19, GOLD, y=-5.1, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
